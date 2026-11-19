import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import bench
import harness
from ablation import resume
from model_client import ModelError


class QueueTests(unittest.TestCase):
    def test_one_transport_failure_does_not_stop_other_tasks_or_models(self):
        jobs = [dict(model=m, case_id=i) for i in range(3) for m in ['qwen', 'other']]
        def job(item):
            if item == dict(model='qwen', case_id=0):
                raise ModelError('stream truncated')
            return item
        updates = []
        results, errors, paused = resume.execute_queues(jobs, job,
            lambda *args: updates.append(args), workers=1)
        self.assertEqual(len(results), 5)
        self.assertEqual(len(errors), 1)
        self.assertTrue(errors[0]['transport'])
        self.assertEqual(paused, [])
        self.assertEqual(len(updates[-1][-1]), 0)

    def test_repeated_outage_pauses_only_affected_model(self):
        jobs = [dict(model=m, case_id=i) for i in range(8) for m in ['down', 'up']]
        def job(item):
            if item['model'] == 'down':
                raise ModelError('HTTP 503')
            return item
        results, errors, paused = resume.execute_queues(jobs, job, lambda *a: None, workers=1)
        self.assertEqual([r['case_id'] for r in results], list(range(8)))
        self.assertEqual(len(errors), 3)
        self.assertEqual(paused, ['down'])

    def test_gpu_or_integrity_failure_stops_new_work(self):
        jobs = [dict(model='one', case_id=i) for i in range(5)]
        def job(item):
            raise RuntimeError('GPU transport failed')
        results, errors, paused = resume.execute_queues(jobs, job, lambda *a: None, workers=1)
        self.assertEqual(results, [])
        self.assertEqual(len(errors), 1)
        self.assertFalse(errors[0]['transport'])


class JournalTests(unittest.TestCase):
    def test_existing_empty_response_is_replayed_without_resampling(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            folder = run / 'api-calls'
            key = harness.fingerprint(dict(messages=[], max_tokens=16384))
            response = dict(content='', usage={'completion_tokens': 16384}, finish_reason='length')
            bench.write_json(folder / key / 'call-01.json', dict(status='completed', response=response))
            class Client:
                def complete(self, *args):
                    raise AssertionError('Completed failure must not be resampled')
            journal = resume.RecoveryJournal(Client(), folder, run,
                dict(prior_call_count_by_request={}, attempts_per_request=3), delay=0)
            self.assertEqual(journal.complete([], 16384), response)

    def test_new_retry_allowance_is_bounded_and_does_not_reset_on_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            folder = run / 'api-calls'
            key = harness.fingerprint(dict(messages=[], max_tokens=10))
            for index in range(3):
                bench.write_json(folder / key / f'call-{index + 1:02d}.json', dict(status='api_error'))
            original = {p: p.read_bytes() for p in (folder / key).glob('*.json')}
            class Client:
                calls = 0
                def complete(self, *args):
                    self.calls += 1
                    raise ModelError('stream truncated')
            client = Client()
            ledger = dict(prior_call_count_by_request={str((folder / key).relative_to(run)): 3},
                          attempts_per_request=3)
            for _ in range(2):
                with self.assertRaises(ModelError):
                    resume.RecoveryJournal(client, folder, run, ledger, delay=0).complete([], 10)
            self.assertEqual(client.calls, 3)
            self.assertEqual(len(list((folder / key).glob('call-*.json'))), 6)
            self.assertTrue(all(p.read_bytes() == data for p, data in original.items()))

    def test_inflight_is_never_silently_retried(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            folder = run / 'api-calls'
            key = harness.fingerprint(dict(messages=[], max_tokens=10))
            bench.write_json(folder / key / 'call-01.json', dict(status='inflight'))
            with self.assertRaisesRegex(ModelError, 'unknown billing'):
                resume.RecoveryJournal(None, folder, run,
                    dict(prior_call_count_by_request={}, attempts_per_request=3)).complete([], 10)

    def test_prepare_is_single_use_and_preserves_every_existing_artifact(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            bench.write_json(run / 'manifest.json', {'frozen': True})
            failed = run / 'episodes/no_report/model/task/result.json'
            bench.write_json(failed, dict(status='completed', success=False))
            ledger = resume.prepare(run, dict(commands=[]))
            self.assertEqual(ledger['preserved_artifacts'][str(failed.relative_to(run))], bench.digest(failed))
            with self.assertRaises(FileExistsError):
                resume.prepare(run, dict(commands=[]))

    def test_verify_detects_changes_to_completed_failed_results(self):
        with tempfile.TemporaryDirectory() as tmp:
            run = Path(tmp)
            bench.write_json(run / 'manifest.json', {'frozen': True})
            failed = run / 'episodes/no_report/model/task/result.json'
            bench.write_json(failed, dict(status='completed', success=False))
            bench.write_json(run / 'recoveries' / resume.recover.LABEL / 'ledger.json',
                dict(adapter_sha256=bench.digest(resume.recover.__file__),
                     original_manifest_sha256=bench.digest(run / 'manifest.json')))
            resume.prepare(run, dict(commands=[]))
            resume.verify(run)
            bench.write_json(failed, dict(status='completed', success=True))
            with self.assertRaises(AssertionError):
                resume.verify(run)


if __name__ == '__main__':
    unittest.main()
