#!/usr/bin/env python3
"""Collect an unpruned, resumable public GitHub bug research snapshot.

Uses the existing gh login; credentials are never written to the snapshot.
Collection status is deliberately separate from a human/LLM technical review.
"""

import argparse
import base64
import concurrent.futures
import datetime as dt
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import subprocess
import threading
import time
import urllib.parse


REPOSITORIES = [
    'ROCm/aiter', 'ROCm/composable_kernel', 'ROCm/rocPRIM', 'ROCm/rocWMMA',
    'ROCm/rocm-libraries', 'triton-lang/triton', 'ROCm/hipCUB',
    'ROCm/rocThrust', 'ROCm/hipBLASLt', 'ROCm/rocBLAS', 'ROCm/MIOpen',
]
TERMS = ['fix', 'bug', 'incorrect', 'wrong', 'crash', 'hang', 'deadlock',
         'overflow', 'race', 'oob', 'regression', 'correctness', 'accuracy',
         'nan', 'corrupt', 'miscompile', 'underflow', 'bounds', 'alignment',
         'barrier', 'stride']
TERM_GROUPS = [' OR '.join(TERMS[i:i + 6]) for i in range(0, len(TERMS), 6)]
GRAPHQL = '''query($ids:[ID!]!){nodes(ids:$ids){
  ... on PullRequest {id number title body url state createdAt updatedAt closedAt mergedAt
    headRefOid baseRefOid mergeCommit{oid} changedFiles additions deletions
    comments(first:20){totalCount pageInfo{hasNextPage endCursor} nodes{id body url createdAt updatedAt}}
    reviews(first:20){totalCount pageInfo{hasNextPage endCursor} nodes{id body url state submittedAt}}}
  ... on Issue {id number title body url state createdAt updatedAt closedAt
    comments(first:20){totalCount pageInfo{hasNextPage endCursor} nodes{id body url createdAt updatedAt}}}
} rateLimit{remaining resetAt cost}}'''


def stamp():
    return dt.datetime.now(dt.timezone.utc).isoformat()


def write_json(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(path)


def read_json(path):
    return json.loads(path.read_text())


class RateLimited(RuntimeError):
    """REST evidence remains pending rather than becoming unavailable."""


class Collector:
    def __init__(self, args):
        self.args = args
        self.cache = Path(args.cache)
        self.output = Path(args.output)
        self.cache.mkdir(parents=True, exist_ok=True)
        self.lock = threading.Lock()
        self.next_search = 0.0
        self.errors = []
        self.rest_rate_limited = threading.Event()

    def api(self, endpoint, payload=None, accept=None, search=False):
        is_rest_evidence = not search and endpoint != 'graphql'
        if is_rest_evidence and self.rest_rate_limited.is_set():
            raise RateLimited('REST quota exhausted; resume collection after quota reset')
        if search:
            with self.lock:
                wait = max(0, self.next_search - time.monotonic())
                self.next_search = max(time.monotonic(), self.next_search) + 2.2
            if wait:
                time.sleep(wait)
        command = ['gh', 'api', endpoint]
        if payload is not None:
            command += ['--input', '-']
        if accept:
            command += ['-H', 'Accept: ' + accept]
        for attempt in range(5):
            try:
                result = subprocess.run(command, input=json.dumps(payload) if payload else None,
                                        capture_output=True, text=True, encoding='utf-8',
                                        errors='surrogateescape', timeout=180)
                if result.returncode == 0:
                    return result.stdout
                error = result.stderr.strip()[:800]
                if result.stdout.startswith('{'):
                    error += ' ' + result.stdout[:800]
            except subprocess.TimeoutExpired:
                error = 'GitHub request timed out after 180 seconds'
            if endpoint == 'graphql' and any(code in error for code in ['502', '503', '504']):
                raise RuntimeError(error)  # metadata caller bisects the payload
            if 'rate limit' in error.lower() or '429' in error:
                if is_rest_evidence:
                    self.rest_rate_limited.set()
                    raise RateLimited(error)
                delay = 60
            elif any(code in error for code in ['502', '503', '504', 'timeout', 'timed out',
                                                'connection reset', 'EOF', 'TLS handshake',
                                                'error connecting', 'no such host']):
                delay = 2 ** attempt
            else:
                raise RuntimeError(error)
            print(json.dumps({'event': 'retry', 'endpoint': endpoint[:150], 'delay_s': delay,
                              'attempt': attempt + 1}), flush=True)
            time.sleep(delay)
        raise RuntimeError(error)

    def search_page(self, query, page):
        key = hashlib.sha256(f'{query}\n{page}'.encode()).hexdigest()
        path = self.cache / 'search-pages' / (key + '.json')
        if path.exists() and not self.args.refresh_search:
            cached = read_json(path)
            if not cached.get('incomplete_results'):
                return cached
        endpoint = 'search/issues?' + urllib.parse.urlencode(
            {'q': query, 'per_page': 100, 'page': page, 'sort': 'created', 'order': 'asc'})
        for attempt in range(3):
            data = json.loads(self.api(endpoint, search=True))
            if not data.get('incomplete_results'):
                break
            time.sleep(2)
        record = dict(query=query, page=page, retrieved_at=stamp(), **data)
        write_json(path, record)
        return record

    def search_interval(self, prefix, start, end):
        query = f'{prefix} created:{start}..{end}'
        first = self.search_page(query, 1)
        count = first['total_count']
        if count > 1000:
            a, b = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
            if a == b:
                raise RuntimeError('More than 1000 matches in one day: ' + query)
            middle = a + (b - a) // 2
            return (self.search_interval(prefix, start, middle.isoformat()) +
                    self.search_interval(prefix, (middle + dt.timedelta(days=1)).isoformat(), end))
        pages = [first]
        for page in range(2, math.ceil(count / 100) + 1):
            pages.append(self.search_page(query, page))
        urls = {i['html_url'] for page in pages for i in page['items']}
        complete = len(urls) == count and not any(p.get('incomplete_results') for p in pages)
        return [dict(query=query, expected=count, retrieved_unique=len(urls), complete=complete,
                     page_keys=[hashlib.sha256(f'{query}\n{p["page"]}'.encode()).hexdigest() for p in pages])]

    def search_repo(self, repo):
        coverage_path = self.cache / 'coverage' / (repo.replace('/', '--') + '.json')
        if (coverage_path.exists() and not self.args.refresh_search
                and read_json(coverage_path).get('complete')
                and read_json(coverage_path).get('cutoff') == self.args.cutoff):
            print(json.dumps({'event': 'search_cached', 'repo': repo}), flush=True)
            return
        restrictions = f'repo:{repo}'
        # Triton is cross-vendor: require explicit AMD/ROCm/gfx text for this search.
        if repo == 'triton-lang/triton':
            restrictions += ' (AMD OR ROCm OR gfx)'
        search_fields = 'in:title,body' if repo == 'triton-lang/triton' else 'in:title'
        # GitHub permits at most five Boolean operators in one search. Triton's
        # AMD selector consumes two of them, leaving room for four bug terms.
        groups = ([' OR '.join(TERMS[i:i + 4]) for i in range(0, len(TERMS), 4)]
                  if repo == 'triton-lang/triton' else TERM_GROUPS)
        prefixes = [f'{restrictions} ({terms}) {search_fields}' for terms in groups]
        prefixes.append(f'{restrictions} label:bug')
        leaves = []
        for prefix in prefixes:
            leaves.extend(self.search_interval(prefix, '2008-01-01', self.args.cutoff))
            print(json.dumps({'event': 'query_complete', 'repo': repo, 'prefix': prefix,
                              'leaves': len(leaves)}), flush=True)
        write_json(coverage_path, dict(repo=repo, cutoff=self.args.cutoff, retrieved_at=stamp(),
                                      leaves=leaves, complete=all(l['complete'] for l in leaves)))

    def discovered(self):
        records = {}
        for p in sorted((self.cache / 'search-pages').glob('*.json')):
            page = read_json(p)
            for i in page['items']:
                repo = i['repository_url'].removeprefix('https://api.github.com/repos/')
                key = (repo, i['number'])
                if repo not in self.args.repos or i['created_at'][:10] > self.args.cutoff:
                    continue
                index = dict(repo=repo, number=i['number'], node_id=i['node_id'],
                             kind='pull_request' if 'pull_request' in i else 'issue',
                             title=i['title'], body=i.get('body'), url=i['html_url'],
                             state=i['state'], created_at=i['created_at'], updated_at=i['updated_at'],
                             closed_at=i.get('closed_at'), labels=[x['name'] for x in i['labels']],
                             comments=i['comments'], discovered_via=[])
                if key not in records:
                    records[key] = index
                records[key]['discovered_via'].append(page['query'])
        # Retain every prior inspected record, including all previously excluded ones.
        previous = Path(__file__).parent / 'amd-prs-expanded-20261111/catalog.json'
        if previous.exists():
            for s in read_json(previous)['sources']:
                key = (s['repo'], s['number'])
                if key not in records:
                    records[key] = dict(repo=s['repo'], number=s['number'], kind='pull_request',
                                        title=s['title'], url=s['url'], body=None, node_id=None,
                                        state='closed', labels=[], discovered_via=['prior_catalog'])
                records[key]['prior_assessment'] = dict(disposition=s['disposition'], reason=s['reason'],
                                                        candidate_ids=s['candidate_ids'])
        for r in records.values():
            r['discovered_via'] = sorted(set(r['discovered_via']))
        return sorted(records.values(), key=lambda x: (x['repo'], x['number']))

    def record_path(self, record):
        return self.cache / 'records' / record['repo'].replace('/', '--') / f'{record["number"]}.json'

    def enrich_batch(self, batch):
        # Older explicitly seeded records may not have a GraphQL node ID.
        for r in batch:
            if not r.get('node_id'):
                issue = json.loads(self.api(f'repos/{r["repo"]}/issues/{r["number"]}'))
                r.update(node_id=issue['node_id'], body=issue.get('body'),
                         created_at=issue['created_at'], updated_at=issue['updated_at'])
        result = json.loads(self.api('graphql', {'query': GRAPHQL, 'variables': {'ids': [r['node_id'] for r in batch]}}))
        if result.get('errors'):
            raise RuntimeError(str(result['errors'])[:1000])
        if len(result['data']['nodes']) != len(batch):
            raise RuntimeError('GraphQL result count does not match requested records')
        for r, detail in zip(batch, result['data']['nodes']):
            if detail is None:
                self.errors.append(dict(url=r['url'], phase='graphql', error='Node unavailable'))
                continue
            if detail['id'] != r['node_id']:
                raise RuntimeError('GraphQL returned a different record ID')
            for field in ['comments', 'reviews']:
                if field in detail:
                    connection = detail[field]
                    connection['collection_complete'] = (
                        not connection['pageInfo']['hasNextPage'] and
                        len(connection['nodes']) == connection['totalCount'])
            path = self.record_path(r)
            previous = read_json(path) if path.exists() else {}
            previous.update(index=r, detail=detail, metadata_retrieved_at=stamp(),
                            review_status='prior_notes_available' if r.get('prior_assessment') else 'collected_not_technically_reviewed')
            write_json(path, previous)

    def enrich_resilient(self, batch):
        try:
            self.enrich_batch(batch)
        except (RuntimeError, subprocess.TimeoutExpired):
            if len(batch) == 1:
                raise
            # Large comment/review payloads can time out even with few nodes.
            middle = len(batch) // 2
            self.enrich_resilient(batch[:middle])
            self.enrich_resilient(batch[middle:])

    def paginate_connection(self, r, field, cursor):
        fields = 'id body url createdAt updatedAt' if field == 'comments' else 'id body url state submittedAt'
        typename = 'PullRequest' if r['index']['kind'] == 'pull_request' else 'Issue'
        query = ('query($id:ID!,$cursor:String!){node(id:$id){... on ' + typename + '{' + field +
                 '(first:100,after:$cursor){totalCount pageInfo{hasNextPage endCursor} nodes{' + fields + '}}}}}')
        data = json.loads(self.api('graphql', {'query': query, 'variables': {'id': r['detail']['id'], 'cursor': cursor}}))
        if data.get('errors'):
            raise RuntimeError(str(data['errors'])[:600])
        return data['data']['node'][field]

    def complete_discussions(self, record):
        path = self.record_path(record)
        if not path.exists():
            return
        r = read_json(path)
        for field in ['comments', 'reviews']:
            if field not in r['detail']:
                continue
            connection = r['detail'][field]
            while connection['pageInfo']['hasNextPage']:
                page = self.paginate_connection(r, field, connection['pageInfo']['endCursor'])
                connection['nodes'].extend(page['nodes'])
                connection['pageInfo'] = page['pageInfo']
            connection['collection_complete'] = len(connection['nodes']) == connection['totalCount']
        write_json(path, r)

    def discussions(self):
        todo = []
        for index in self.discovered():
            path = self.record_path(index)
            if not path.exists():
                continue
            r = read_json(path)
            if any(r['detail'].get(k, {}).get('pageInfo', {}).get('hasNextPage') for k in ['comments', 'reviews']):
                todo.append(index)
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            futures = {pool.submit(self.complete_discussions, r): r for r in todo}
            for f in concurrent.futures.as_completed(futures):
                try:
                    f.result()
                except Exception as error:
                    self.errors.append(dict(url=futures[f]['url'], phase='discussion', error=str(error)[:1000]))
        write_json(self.cache / 'discussion-errors.json', self.errors)
        print(json.dumps(dict(event='discussions_complete', requested=len(todo), errors=len(self.errors))), flush=True)

    def evidence(self, record):
        path = self.record_path(record)
        if not path.exists():
            return {'url': record['url'], 'status': 'metadata_missing'}
        r = read_json(path)
        for field in ['comments', 'reviews']:
            if field not in r['detail']:
                continue
            connection = r['detail'][field]
            while connection['pageInfo']['hasNextPage']:
                page = self.paginate_connection(r, field, connection['pageInfo']['endCursor'])
                connection['nodes'].extend(page['nodes'])
                connection['pageInfo'] = page['pageInfo']
            connection['collection_complete'] = len(connection['nodes']) == connection['totalCount']
        if record['kind'] == 'pull_request' and 'diff' not in r and 'file_patches' not in r:
            try:
                diff = self.api(f'repos/{record["repo"]}/pulls/{record["number"]}',
                                accept='application/vnd.github.diff')
                if diff and not diff.startswith('diff --git '):
                    raise RuntimeError('Endpoint returned non-diff text')
                raw_diff = diff.encode('utf-8', errors='surrogateescape')
                r['diff'] = raw_diff.decode('utf-8', errors='replace')
                r['diff_sha256'] = hashlib.sha256(raw_diff).hexdigest()
                if r['diff'] != diff:
                    # Some historical patches contain Latin-1 or arbitrary bytes.
                    # Preserve exact bytes as well as the readable text view.
                    r['diff_bytes_base64'] = base64.b64encode(raw_diff).decode('ascii')
                    r['diff_text_has_replacement_characters'] = True
                r['diff_retrieved_at'] = stamp()
                r['diff_file_headers'] = len(re.findall(r'^diff --git ', diff, re.M))
                r['diff_file_count_matches_metadata'] = r['diff_file_headers'] == r['detail']['changedFiles']
                r['diff_status'] = 'available'
                r.pop('diff_error', None)
            except RateLimited:
                write_json(path, r)
                raise
            except (RuntimeError, subprocess.TimeoutExpired) as error:
                r['diff_status'] = 'unavailable'
                r['diff_error'] = str(error)[:800]
                # Large PRs can exceed the diff endpoint's 20,000-line limit.
                # Preserve paginated file evidence instead of dropping them.
                try:
                    files, page = [], 1
                    while True:
                        part = json.loads(self.api(f'repos/{record["repo"]}/pulls/{record["number"]}/files?per_page=100&page={page}'))
                        files.extend(part)
                        if len(part) < 100 or len(files) >= r['detail']['changedFiles']:
                            break
                        if page >= 30:
                            break  # GitHub documents a 3,000-file maximum.
                        page += 1
                    r['file_patches'] = files
                    r['file_list_complete'] = len(files) == r['detail']['changedFiles']
                    r['diff_status'] = 'file_patches_available'
                except RateLimited:
                    r.pop('diff_status', None)
                    write_json(path, r)
                    raise
                except (RuntimeError, subprocess.TimeoutExpired) as error:
                    r['file_patch_error'] = str(error)[:800]
        # A failed inline-comment request must not discard a downloaded patch.
        write_json(path, r)
        if record['kind'] == 'pull_request' and not r.get('inline_review_comments_collected'):
            # No submitted reviews means no public submitted review comments.
            comments, page = [], 1
            if r['detail'].get('reviews', {}).get('totalCount', 0):
                while True:
                    part = json.loads(self.api(f'repos/{record["repo"]}/pulls/{record["number"]}/comments?per_page=100&page={page}'))
                    comments.extend(part)
                    if len(part) < 100:
                        break
                    page += 1
            r['inline_review_comments'] = comments
            r['inline_review_comments_collected'] = True
        r['evidence_checked_at'] = stamp()
        write_json(path, r)
        return {'url': record['url'], 'status': r.get('diff_status', 'issue_discussion')}

    def metadata(self, records=None):
        records = self.discovered() if records is None else records
        batches = []
        todo = [r for r in records if not self.record_path(r).exists()]
        for i in range(0, len(todo), 25):
            batches.append(todo[i:i + 25])
        with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
            futures = {pool.submit(self.enrich_resilient, b): b for b in batches}
            for i, f in enumerate(concurrent.futures.as_completed(futures), 1):
                try:
                    f.result()
                except Exception as error:
                    self.errors.append(dict(phase='metadata', urls=[r['url'] for r in futures[f]], error=str(error)[:1000]))
                if i % 10 == 0 or i == len(batches):
                    print(json.dumps({'event': 'metadata_progress', 'batches': i, 'total': len(batches),
                                      'errors': len(self.errors)}), flush=True)
        write_json(self.cache / 'metadata-errors.json', self.errors)

    def collect(self):
        records = self.discovered()
        print(json.dumps({'event': 'discovered', 'records': len(records),
                          'prs': sum(r['kind'] == 'pull_request' for r in records)}), flush=True)
        self.metadata(records)
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.args.workers) as pool:
            futures = {pool.submit(self.evidence, r): r for r in records}
            counts = {}
            for i, f in enumerate(concurrent.futures.as_completed(futures), 1):
                try:
                    outcome = f.result()
                    counts[outcome['status']] = counts.get(outcome['status'], 0) + 1
                except RateLimited as error:
                    self.errors.append(dict(phase='evidence_paused', url=futures[f]['url'], error=str(error)[:1000]))
                    for pending in futures:
                        pending.cancel()
                    write_json(self.cache / 'errors.json', self.errors)
                    print(json.dumps(dict(event='evidence_paused', reason='REST rate limit; cache retained')), flush=True)
                    break
                except Exception as error:
                    self.errors.append(dict(phase='evidence', url=futures[f]['url'], error=str(error)[:1000]))
                if i % 100 == 0 or i == len(records):
                    print(json.dumps({'event': 'evidence_progress', 'finished': i, 'total': len(records),
                                      'counts': counts, 'errors': len(self.errors)}), flush=True)
                    write_json(self.cache / 'errors.json', self.errors)

    def pack(self):
        self.output.mkdir(parents=True, exist_ok=True)
        records = self.discovered()
        summaries, files = [], []
        for repo in sorted({r['repo'] for r in records}):
            subset = [r for r in records if r['repo'] == repo]
            rows = []
            for index in subset:
                path = self.record_path(index)
                r = read_json(path) if path.exists() else dict(index=index, review_status='discovered_only')
                # Keep the latest search membership / prior notes even for cached metadata.
                r['index'] = index
                rows.append(r)
            name = repo.replace('/', '--')
            raw = ''.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + '\n' for r in rows).encode()
            compressed = gzip.compress(raw, mtime=0)
            archive = self.output / (name + '.jsonl.gz')
            archive.write_bytes(compressed)
            summary = dict(repo=repo, records=len(rows),
                           pull_requests=sum(r['index']['kind'] == 'pull_request' for r in rows),
                           issues=sum(r['index']['kind'] == 'issue' for r in rows),
                           metadata_collected=sum('detail' in r for r in rows),
                           diffs_available=sum(r.get('diff_status') == 'available' for r in rows),
                           diff_file_count_mismatches=sum(r.get('diff_file_count_matches_metadata') is False for r in rows),
                           diff_unavailable=sum(r.get('diff_status') == 'unavailable' for r in rows),
                           diff_not_collected=sum(r['index']['kind'] == 'pull_request' and not r.get('diff_status') for r in rows),
                           file_patch_fallbacks=sum(r.get('diff_status') == 'file_patches_available' for r in rows),
                           inline_review_comments_collected=sum(len(r.get('inline_review_comments', [])) for r in rows),
                           inline_review_collections_complete=sum(r.get('inline_review_comments_collected') is True for r in rows),
                           comments_collected=sum(len(r.get('detail', {}).get('comments', {}).get('nodes', [])) for r in rows),
                           reviews_collected=sum(len(r.get('detail', {}).get('reviews', {}).get('nodes', [])) for r in rows),
                           incomplete_connections=sum((c['pageInfo']['hasNextPage'] or len(c['nodes']) != c['totalCount']) for r in rows
                               for k in ['comments', 'reviews'] if (c := r.get('detail', {}).get(k)) is not None),
                           prior_notes_available=sum(bool(r['index'].get('prior_assessment')) for r in rows))
            summaries.append(summary)
            files.append(dict(path=archive.name, bytes=len(compressed), sha256=hashlib.sha256(compressed).hexdigest()))
            lines = [f'# {repo}: unpruned collection', '',
                     'All rows are retained for later review. Collection is not technical validation.', '',
                     '| Record | State | Evidence | Title |', '|---|---|---|---|']
            for r in rows:
                i = r['index']; d = r.get('detail', {})
                state = 'merged' if d.get('mergedAt') else str(d.get('state', i.get('state', 'unknown'))).lower()
                evidence = r.get('diff_status', ('patch not collected' if i['kind'] == 'pull_request' else 'discussion') if d else 'discovered only')
                title = i['title'].replace('|', '\\|').replace('\n', ' ')
                lines.append(f'| [{i["kind"]} #{i["number"]}]({i["url"]}) | {state} | {evidence} | {title} |')
            (self.output / (name + '.md')).write_text('\n'.join(lines) + '\n')
        # Preserve original-commit, compiler-source, license and selected patch
        # follow-ups as research evidence, even when not found by keyword search.
        followups = []
        for path in sorted((self.cache / 'followups').glob('*.json')):
            raw = path.read_bytes()
            data = json.loads(raw)
            followups.append(dict(name=path.name, source_sha256=hashlib.sha256(raw).hexdigest(), data=data))
            if path.name.endswith('-license.json') and isinstance(data, dict) and data.get('content'):
                dest = self.output / 'licenses' / path.name.replace('.json', '.txt')
                dest.parent.mkdir(exist_ok=True)
                license_text = base64.b64decode(data['content']).decode('utf-8')
                dest.write_text('\n'.join(line.rstrip() for line in license_text.splitlines()).rstrip() + '\n')
        followup_archives = []
        if followups:
            raw = ''.join(json.dumps(r, ensure_ascii=False, separators=(',', ':')) + '\n' for r in followups).encode()
            compressed = gzip.compress(raw, mtime=0)
            dest = self.output / 'followups.jsonl.gz'
            dest.write_bytes(compressed)
            followup_archives.append(dict(path=dest.name, records=len(followups), bytes=len(compressed),
                                          sha256=hashlib.sha256(compressed).hexdigest()))
            write_json(self.output / 'followup-index.json', [dict(name=r['name'], source_sha256=r['source_sha256']) for r in followups])
        coverages = [read_json(p) for p in sorted((self.cache / 'coverage').glob('*.json'))]
        manifest = dict(cutoff=self.args.cutoff, snapshot_written_at=stamp(), repositories=self.args.repos,
                        query_term_groups=TERM_GROUPS, source='Public GitHub API using gh',
                        review_policy='Retain every discovered record. No pruning, no inferred benchmark admission, no inferred manual or LLM technical review.',
                        limitations=['Search terms and the bug label do not identify every bug in a repository.',
                                     'Triton queries require explicit AMD/ROCm/gfx text.',
                                     'Arbitrary linked issues are not automatically recursively collected; selected original-commit and compiler follow-ups are recorded separately.',
                                     'Creation date cutoff does not freeze subsequent edits or PR head movement.',
                                     'A complete diff response can contain binary notices or differ from changing PR metadata.'],
                        coverage=coverages, per_repository=summaries, archives=files,
                        followup_archives=followup_archives,
                        totals={k: sum(s[k] for s in summaries) for k in summaries[0] if k != 'repo'} if summaries else {})
        write_json(self.output / 'manifest.json', manifest)
        print(json.dumps({'event': 'packed', 'totals': manifest['totals'],
                          'compressed_bytes': sum(f['bytes'] for f in files)}), flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('phase', choices=['search', 'metadata', 'discussions', 'collect', 'pack', 'all'])
    p.add_argument('--cache', default='/home/shijyang/amd-bug-collection-cache')
    p.add_argument('--output', default=str(Path(__file__).parent / 'amd-bugs-unpruned-20261111'))
    p.add_argument('--cutoff', default='2026-11-11')
    p.add_argument('--repos', nargs='+', default=REPOSITORIES)
    p.add_argument('--workers', type=int, default=5)
    p.add_argument('--refresh-search', action='store_true')
    args = p.parse_args()
    c = Collector(args)
    if args.phase in ['search', 'all']:
        for repo in args.repos:
            c.search_repo(repo)
    if args.phase in ['collect', 'all']:
        c.collect()
    if args.phase == 'metadata':
        c.metadata()
    if args.phase == 'discussions':
        c.discussions()
    if args.phase in ['pack', 'all']:
        c.pack()


if __name__ == '__main__':
    main()
