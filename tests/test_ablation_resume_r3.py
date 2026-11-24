import json
from pathlib import Path
import queue
import tempfile
import unittest
from unittest.mock import patch

import bench
from ablation import resume_r3 as r3


class ReplacementRecoveryTests(unittest.TestCase):
    def setup_run(self, root):
        bench.write_json(root / 'manifest.json', {'frozen': True})
        bench.write_json(root / 'recoveries' / r3.resume.LABEL / 'ledger.json',
                         {'preserved_artifacts': {}})
        failed = root / 'episodes/one_response/model/failed/result.json'
        bench.write_json(failed, {'status': 'completed', 'success': False})
        output = root / 'episodes/one_response/model/pending/final.json'
        bench.write_json(output, {'status': 'remote_error', 'exit_code': 1})
        transport = output.with_name('final.transport-1.json')
        bench.write_json(transport, {'status': 'remote_error', 'exit_code': 1})
        return failed, output, transport

    def test_only_unscored_canonical_error_may_be_superseded(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(r3.resume, 'verify'):
            root = Path(tmp)
            failed, output, transport = self.setup_run(root)
            original_error = output.read_bytes()
            ledger = r3.prepare(root, {'commands': []})
            self.assertEqual(ledger['completed_at_preparation'], 1)
            self.assertIn(str(failed.relative_to(root)), ledger['preserved_artifacts'])
            self.assertIn(str(transport.relative_to(root)), ledger['preserved_artifacts'])
            self.assertEqual(len(ledger['superseded_transport_reports']), 1)
            item = ledger['superseded_transport_reports'][0]
            archive = root / 'recoveries' / r3.LABEL / item['archive_path']
            self.assertEqual(archive.read_bytes(), original_error)
            bench.write_json(output, {'status': 'executed'})
            r3.verify(root)
            bench.write_json(failed, {'status': 'completed', 'success': True})
            with self.assertRaises(AssertionError):
                r3.verify(root)

    def test_archived_error_and_transport_log_are_immutable(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(r3.resume, 'verify'):
            root = Path(tmp)
            _, _, transport = self.setup_run(root)
            ledger = r3.prepare(root, {'commands': []})
            old = transport.read_bytes()
            bench.write_json(transport, {'status': 'executed'})
            with self.assertRaises(AssertionError):
                r3.verify(root)
            transport.write_bytes(old)
            item = ledger['superseded_transport_reports'][0]
            archive = root / 'recoveries' / r3.LABEL / item['archive_path']
            bench.write_json(archive, {'status': 'executed'})
            with self.assertRaises(AssertionError):
                r3.verify(root)

    def test_preparation_cannot_reset_allowance_or_resolve_inflight(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(r3.resume, 'verify'):
            root = Path(tmp)
            self.setup_run(root)
            call = root / 'episodes/one_response/model/pending/api-calls/request/call-01.json'
            bench.write_json(call, {'status': 'inflight'})
            with self.assertRaisesRegex(RuntimeError, 'inflight'):
                r3.prepare(root, {})
            self.assertFalse((root / 'recoveries' / r3.LABEL).exists())
            bench.write_json(call, {'status': 'api_error'})
            ledger = r3.prepare(root, {})
            self.assertEqual(ledger['prior_call_count_by_request'][str(call.parent.relative_to(root))], 1)
            with self.assertRaises(FileExistsError):
                r3.prepare(root, {})

    def test_transport_attempts_append_after_numeric_maximum(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidate = root / 'kernel.hip'
            candidate.write_text('saved proposal')
            output = root / 'final.json'
            originals = {}
            for i in range(1, 13):
                p = root / f'final.transport-{i}.json'
                bench.write_json(p, {'status': 'remote_error', 'attempt': i})
                originals[p] = p.read_bytes()
            paths = []
            def evaluate(cid, source, path, split):
                paths.append(path.name)
                return {'status': 'executed', 'source_sha256': bench.digest(source)}
            pool = r3.AppendOnlyEvaluatorPool.__new__(r3.AppendOnlyEvaluatorPool)
            pool.available = queue.Queue()
            pool.available.put((2, evaluate))
            result = pool('case', candidate, output, 'all')
            self.assertEqual(paths, ['final.transport-13.json'])
            self.assertEqual(result['evaluator_slot'], 2)
            self.assertTrue(all(p.read_bytes() == value for p, value in originals.items()))
            self.assertEqual(json.loads(output.read_text()), result)


if __name__ == '__main__':
    unittest.main()
