import json
from pathlib import Path
import tempfile
import unittest

import bench
import harness
from gateway_sweep import model_slug
from multi_model.course import adopt
from multi_model.journal import Journal
from model_client import ModelError


class AdoptionTests(unittest.TestCase):
    def test_only_selected_models_are_copied_and_parent_is_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent, target = Path(tmp)/'parent', Path(tmp)/'target'
            for model in ['selected', 'excluded']:
                bench.write_json(parent/'episodes/no_report'/model_slug(model)/'amd001/result.json',
                                 dict(status='completed', success=False))
            before = {p:p.read_bytes() for p in parent.rglob('*.json')}
            ledger = adopt(parent, target, ['selected'])
            self.assertEqual(ledger['completed_reused'], 1)
            self.assertEqual(len(list(target.rglob('result.json'))), 1)
            self.assertTrue(all(p.read_bytes()==data for p,data in before.items()))

    def test_interrupted_call_keeps_original_budget_and_unknown_usage(self):
        class FailingClient:
            calls = 0
            def complete(self, *args):
                self.calls += 1
                raise ModelError('fixture outage')
        with tempfile.TemporaryDirectory() as tmp:
            parent, target = Path(tmp)/'parent', Path(tmp)/'target'
            key = harness.fingerprint(dict(messages=[], max_tokens=16384))
            relative = Path('episodes/no_report')/model_slug('selected')/'amd001/api-calls'/key/'call-01.json'
            record = dict(status='inflight', request_sha256=key, usage=None, possibly_billed=True)
            bench.write_json(parent/relative, record)
            ledger = adopt(parent, target, ['selected'])
            self.assertEqual(json.loads((parent/relative).read_text()), record)
            copied = json.loads((target/relative).read_text())
            self.assertTrue(copied['interrupted_by_user'])
            self.assertTrue(copied['possibly_billed'])
            self.assertIsNone(copied['usage'])
            self.assertEqual(len(ledger['interrupted_calls']), 1)
            client = FailingClient()
            for _ in range(2):
                with self.assertRaises(ModelError):
                    Journal(client, (target/relative).parent.parent, delay=0).complete([], 16384)
            self.assertEqual(client.calls, 2)

    def test_saved_empty_response_is_reused_after_copy(self):
        class NoNewCalls:
            def complete(self, *args):
                raise AssertionError('Completed responses must not be sampled again')
        with tempfile.TemporaryDirectory() as tmp:
            parent, target = Path(tmp)/'parent', Path(tmp)/'target'
            key = harness.fingerprint(dict(messages=[], max_tokens=16384))
            folder = Path('episodes/no_report')/model_slug('selected')/'amd001/api-calls'
            bench.write_json(parent/folder/key/'call-01.json',
                             dict(status='completed', request_sha256=key, response=dict(content='')))
            adopt(parent, target, ['selected'])
            result = Journal(NoNewCalls(), target/folder).complete([], 16384)
            self.assertEqual(result, dict(content=''))


if __name__ == '__main__':
    unittest.main()
