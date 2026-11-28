import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import bench
from ablation import resume_r4 as r4
from ablation.resume import RecoveryJournal
from model_client import ModelError


class QwenContinuationTests(unittest.TestCase):
    def setup_run(self, root):
        bench.write_json(root / 'manifest.json', {'frozen': True})
        bench.write_json(root / 'recoveries' / r4.resume_r3.LABEL / 'ledger.json',
                         {'preserved_artifacts': {}, 'hardware': {'commands': []}})
        folder = root / 'episodes/feedback/Qwen/pending'
        bench.write_json(folder / 'attempt-1/response.json', {'content': ''})
        bench.write_json(root / 'episodes/feedback/Qwen/failed/result.json',
                         {'status': 'completed', 'success': False})
        return folder

    def test_prior_failures_and_empty_responses_stay_immutable(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(
                r4.resume_r3, 'verify', return_value={'hardware': {'commands': []}}):
            root = Path(tmp)
            folder = self.setup_run(root)
            ledger = r4.prepare(root, {'commands': []}, {'status': 'passed', 'evidence_sha256': {}})
            self.assertEqual(ledger['completed_at_preparation'], 1)
            self.assertEqual(ledger['attempts_per_request'], 3)
            r4.verify(root)
            bench.write_json(folder / 'attempt-1/response.json', {'content': 'different'})
            with self.assertRaises(AssertionError):
                r4.verify(root)

    def test_preparation_refuses_unknown_calls_and_budget_reset(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(
                r4.resume_r3, 'verify', return_value={'hardware': {'commands': []}}):
            root = Path(tmp)
            folder = self.setup_run(root)
            call = folder / 'api-calls/key/call-01.json'
            bench.write_json(call, {'status': 'inflight'})
            with self.assertRaisesRegex(RuntimeError, 'inflight'):
                r4.prepare(root, {'commands': []}, {'status': 'passed', 'evidence_sha256': {}})
            bench.write_json(call, {'status': 'api_error'})
            ledger = r4.prepare(root, {'commands': []}, {'status': 'passed', 'evidence_sha256': {}})
            self.assertEqual(ledger['prior_call_count_by_request'][str(call.parent.relative_to(root))], 1)
            with self.assertRaises(FileExistsError):
                r4.prepare(root, {'commands': []}, {'status': 'passed', 'evidence_sha256': {}})

    def test_same_hardware_and_verified_evidence_required(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(
                r4.resume_r3, 'verify', return_value={'hardware': {'commands': []}}):
            root = Path(tmp)
            self.setup_run(root)
            with self.assertRaises(AssertionError):
                r4.prepare(root, {'commands': ['different']}, {'status': 'passed', 'evidence_sha256': {}})
            with self.assertRaises(AssertionError):
                r4.prepare(root, {'commands': []}, {'status': 'failed', 'evidence_sha256': {}})

    def test_restarting_journal_does_not_grant_more_attempts(self):
        class FailingClient:
            count = 0
            def complete(self, messages, max_tokens):
                self.count += 1
                raise ModelError('connection failure')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            client = FailingClient()
            ledger = {'prior_call_count_by_request': {}, 'attempts_per_request': 3}
            for _ in range(2):
                journal = RecoveryJournal(client, root / 'api', root, ledger, delay=0)
                with self.assertRaises(ModelError):
                    journal.complete([{'role': 'user', 'content': 'saved request'}], 16384)
            self.assertEqual(client.count, 3)
            self.assertEqual(len(list((root / 'api').glob('*/call-*.json'))), 3)


if __name__ == '__main__':
    unittest.main()
