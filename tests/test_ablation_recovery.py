import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import bench
import harness
from ablation import recover
from gateway_sweep import model_slug


class RecoveryTests(unittest.TestCase):
    def test_pending_qwen_calls_archived_completed_failures_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            run=Path(tmp);bench.write_json(run/'manifest.json',{'frozen':True})
            episode=run/'episodes/no_report'/model_slug(recover.MODEL)/'ch001'
            key=harness.fingerprint(dict(messages=[],max_tokens=7))
            call=episode/'api-calls'/key/'call-01.json'
            before=dict(status='inflight',request_sha256=key,usage=None)
            bench.write_json(call,before)
            failed=run/'episodes/one_response'/model_slug('GPT-oss-20B')/'ch001/result.json'
            bench.write_json(failed,dict(status='completed',success=False))
            before_hash=bench.digest(failed)
            ledger=recover.prepare(run)
            self.assertEqual(bench.digest(failed),before_hash)
            self.assertEqual(json.loads(call.read_text())['status'],'interrupted_unknown')
            self.assertEqual(json.loads((run/'recoveries'/recover.LABEL/call.relative_to(run)).read_text()),before)
            self.assertEqual(ledger['prior_call_count_by_request'][str(call.parent.relative_to(run))],1)
            self.assertEqual(len(ledger['preserved_completed_episodes']),1)

    def test_streaming_override_does_not_change_inference_settings(self):
        with patch.object(recover,'ChatClient') as factory:
            recover.new_client('https://host/api',recover.MODEL,'KEY_NAME',timeout=300,
                               protocol='chat',token_parameter='max_completion_tokens')
            _,kwargs=factory.call_args
            self.assertEqual(kwargs,dict(timeout=300,protocol='chat_stream',token_parameter='max_completion_tokens'))

    def test_saved_response_replayed_without_another_api_call(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);folder=root/'api-calls';key=harness.fingerprint(dict(messages=[],max_tokens=7))
            response=dict(content='saved',usage={})
            bench.write_json(folder/key/'call-01.json',dict(status='completed',response=response))
            class Client:
                model=recover.MODEL
                def complete(self,*args):raise AssertionError('Do not resample completed response')
            with patch.object(recover,'RUN',root),patch.object(recover,'LEDGER',{'prior_call_count_by_request':{}}):
                actual=recover.RecoveryJournal(Client(),folder).complete([],7)
            self.assertEqual(actual,response)

    def test_unknown_call_retained_and_new_request_journaled(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);folder=root/'api-calls';key=harness.fingerprint(dict(messages=[],max_tokens=7))
            unknown=dict(status='interrupted_unknown',possibly_billed=True,usage=None)
            bench.write_json(folder/key/'call-01.json',unknown)
            class Client:
                model=recover.MODEL
                def complete(self,*args):
                    assert json.loads((folder/key/'call-02.json').read_text())['status']=='inflight'
                    return dict(content='new',usage={})
            ledger={'prior_call_count_by_request':{str((folder/key).relative_to(root)):1}}
            with patch.object(recover,'RUN',root),patch.object(recover,'LEDGER',ledger):
                recover.RecoveryJournal(Client(),folder).complete([],7)
            self.assertEqual(json.loads((folder/key/'call-01.json').read_text()),unknown)


if __name__=='__main__':unittest.main()
