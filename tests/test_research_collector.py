"""Check collection integrity without network access or GPUs."""

import argparse
import base64
import contextlib
import gzip
import hashlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from research.collect_github_bugs import Collector, RateLimited, REPOSITORIES, read_json, write_json


class CollectorTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.c = Collector(argparse.Namespace(cache=str(root / 'cache'), output=str(root / 'out'),
            cutoff='2026-11-11', repos=REPOSITORIES, refresh_search=False, workers=1))

    def test_split_and_paginate_beyond_github_cap(self):
        def page(query, number):
            span = query.rsplit('created:', 1)[1]
            count = 1001 if span.endswith('01..2026-01-02') else (600 if span.endswith('01') else 401)
            start = (number - 1) * 100
            return dict(page=number, total_count=count, incomplete_results=False,
                        items=[{'html_url': f'{span}/{i}'} for i in range(start, min(start + 100, count))])
        with patch.object(self.c, 'search_page', side_effect=page):
            leaves = self.c.search_interval('repo:example/source bug', '2026-01-01', '2026-01-02')
        self.assertEqual([x['retrieved_unique'] for x in leaves], [600, 401])
        self.assertTrue(all(x['complete'] for x in leaves))
        self.assertEqual(sum(len(x['page_keys']) for x in leaves), 11)

    def test_duplicate_results_do_not_claim_complete_coverage(self):
        result = dict(page=1, total_count=2, incomplete_results=False,
                      items=[{'html_url': 'same'}, {'html_url': 'same'}])
        with patch.object(self.c, 'search_page', return_value=result):
            leaves = self.c.search_interval('repo:a/b bug', '2026-01-01', '2026-01-01')
        self.assertFalse(leaves[0]['complete'])

    def test_queries_obey_boolean_limit_and_preserve_terms(self):
        from research.collect_github_bugs import TERMS
        for repo in ['ROCm/aiter', 'triton-lang/triton']:
            queries = []
            def interval(prefix, *args):
                queries.append(prefix)
                return [dict(complete=True)]
            with patch.object(self.c, 'search_interval', side_effect=interval), contextlib.redirect_stdout(io.StringIO()):
                self.c.search_repo(repo)
            self.assertTrue(all(q.count(' OR ') <= 5 for q in queries))
            for term in TERMS:
                self.assertTrue(any(term in q.replace('(', ' ').replace(')', ' ').split() for q in queries))

    def test_incomplete_cached_page_is_retried(self):
        query = 'repo:a/b bug'; key = hashlib.sha256(f'{query}\n1'.encode()).hexdigest()
        write_json(self.c.cache / 'search-pages' / (key + '.json'), dict(incomplete_results=True))
        fresh = dict(total_count=0, incomplete_results=False, items=[])
        with patch.object(self.c, 'api', return_value=json.dumps(fresh)) as api:
            got = self.c.search_page(query, 1)
        api.assert_called_once()
        self.assertFalse(got['incomplete_results'])

    def test_metadata_bisection_does_not_drop_records(self):
        saved = []
        def enrich(batch):
            if len(batch) > 2:
                raise RuntimeError('HTTP 502')
            saved.extend(batch)
        with patch.object(self.c, 'enrich_batch', side_effect=enrich):
            self.c.enrich_resilient(list(range(7)))
        self.assertEqual(saved, list(range(7)))

    def test_timeout_is_retried(self):
        success = subprocess.CompletedProcess(['gh'], 0, stdout='{}', stderr='')
        with patch('research.collect_github_bugs.subprocess.run', side_effect=[subprocess.TimeoutExpired('gh', 180), success]), \
             patch('research.collect_github_bugs.time.sleep'), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.c.api('repos/a/b/issues/1'), '{}')

    def test_prior_records_are_retained_even_if_previously_excluded(self):
        prior = read_json(Path(__file__).resolve().parents[1] / 'research/amd-prs-expanded-20261111/catalog.json')
        actual = {(r['repo'], r['number']): r for r in self.c.discovered()}
        self.assertEqual(len(actual), len(prior['sources']))
        for s in prior['sources']:
            r = actual[s['repo'], s['number']]
            self.assertEqual(r['prior_assessment']['disposition'], s['disposition'])

    def test_archive_hash_counts_and_roundtrip(self):
        index = dict(repo='ROCm/aiter', number=1, kind='pull_request', title='Example', url='https://github.com/ROCm/aiter/pull/1')
        record = dict(index=index, detail=dict(state='CLOSED', mergedAt='2026-01-01', changedFiles=1,
                      comments=dict(totalCount=1, nodes=[dict(body='discussion')], pageInfo=dict(hasNextPage=False))),
                      diff='diff --git a/x b/x\n', diff_status='available')
        write_json(self.c.record_path(index), record)
        with patch.object(self.c, 'discovered', return_value=[index]), contextlib.redirect_stdout(io.StringIO()):
            self.c.pack()
        manifest = read_json(self.c.output / 'manifest.json')
        item = manifest['archives'][0]; raw = (self.c.output / item['path']).read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), item['sha256'])
        self.assertEqual(json.loads(gzip.decompress(raw)), record)
        self.assertEqual(manifest['totals']['records'], 1)
        self.assertEqual(manifest['totals']['diffs_available'], 1)
        self.assertEqual(manifest['totals']['incomplete_connections'], 0)

    def test_non_utf8_patch_preserves_original_bytes(self):
        index = dict(repo='ROCm/aiter', number=1, kind='pull_request', url='https://github.com/ROCm/aiter/pull/1')
        write_json(self.c.record_path(index), dict(index=index, detail=dict(changedFiles=1)))
        raw = b'diff --git a/x b/x\n+Latin-1: \xc9\n'
        with patch.object(self.c, 'api', return_value=raw.decode('utf-8', errors='surrogateescape')):
            self.c.evidence(index)
        record = read_json(self.c.record_path(index))
        self.assertEqual(base64.b64decode(record['diff_bytes_base64']), raw)
        self.assertEqual(record['diff_sha256'], hashlib.sha256(raw).hexdigest())
        self.assertTrue(record['diff_text_has_replacement_characters'])

    def test_rate_limit_leaves_patch_pending(self):
        index = dict(repo='ROCm/aiter', number=1, kind='pull_request', url='https://github.com/ROCm/aiter/pull/1')
        write_json(self.c.record_path(index), dict(index=index, detail=dict(changedFiles=1)))
        with patch.object(self.c, 'api', side_effect=RateLimited('quota exhausted')):
            with self.assertRaises(RateLimited):
                self.c.evidence(index)
        record = read_json(self.c.record_path(index))
        self.assertNotIn('diff_status', record)


if __name__ == '__main__':
    unittest.main()
