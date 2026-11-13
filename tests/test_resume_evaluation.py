"""Recovery preserves observed scores and reuses already-paid model responses."""
import json
from pathlib import Path
import tempfile
import unittest

import bench
import harness
import resume_evaluation as recovery


class RecoveryTests(unittest.TestCase):
    def setUp(self):
        recovery.STOP.clear()
        recovery.RECOVERY_MAP.clear()
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)

    def test_prepare_preserves_completed_failures(self):
        failed=self.root/'episodes/baseline/model/amd001'
        pending=self.root/'episodes/baseline/model/amd002'
        bench.write_json(failed/'result.json',{'status':'completed','success':False})
        bench.write_json(pending/'result.json',{'status':'api_error','success':False})
        ledger=recovery.prepare_recovery(self.root,'r1')
        self.assertTrue((failed/'result.json').exists())
        self.assertFalse(pending.exists())
        self.assertEqual(len(ledger['records']),1)

    def test_saved_response_is_reused_without_network_charge(self):
        old=self.root/'saved'
        new=self.root/'new'
        messages=[{'role':'user','content':'repair'}]
        request={'messages':messages,'max_tokens':16384}
        response={'content':'code','usage':{'prompt_tokens':10,'completion_tokens':4}}
        bench.write_json(old/'api-calls/call-01.json',{'request_sha256':harness.fingerprint(request),
            'status':'completed','response':response,'seconds':2})
        bench.write_json(old/'attempt-1/request.json',request)
        bench.write_json(old/'attempt-1/response.json',response)
        recovery.RECOVERY_MAP[str(new.resolve())]=old
        class Network:
            def complete(self,*args):
                raise AssertionError('Saved response must not be resampled')
        client=recovery.RecoveringClient(Network(),new/'api-calls')
        self.assertEqual(client.complete(messages,16384),response)
        self.assertEqual(len(list((new/'api-calls').glob('call-*.json'))),1)

    def test_failed_gpu_score_is_replayed_unchanged(self):
        old=self.root/'saved';new=self.root/'new'
        old.mkdir();new.mkdir()
        source='candidate code'
        (old/'final.hip').write_text(source);(new/'final.hip').write_text(source)
        value={'status':'executed','tests':[{'passed':False}]}
        bench.write_json(old/'final.json',value)
        def evaluate(*args):
            raise AssertionError('Numerical failure must not get another GPU draw')
        evaluator=recovery.RecoveringEvaluator(evaluate,new,old)
        self.assertEqual(evaluator('amd001',new/'final.hip',new/'final.json','all'),value)

    def test_new_network_call_is_journaled_before_send(self):
        folder=self.root/'new/api-calls'
        class Network:
            def complete(self,*args):
                value=json.loads((folder/'call-01.json').read_text())
                assert value['status']=='inflight'
                return {'content':'code','usage':{'prompt_tokens':10,'completion_tokens':4}}
        client=recovery.RecoveringClient(Network(),folder)
        client.complete([],16384)
        self.assertEqual(json.loads((folder/'call-01.json').read_text())['status'],'completed')

    def test_inflight_journal_is_not_counted_twice_on_recovery(self):
        old=self.root/'saved';new=self.root/'new'
        request={'messages':[],'max_tokens':16384}
        bench.write_json(old/'api-calls/call-01.json',{'request_sha256':harness.fingerprint(request),
            'status':'inflight','usage':None,'possibly_billed':True})
        bench.write_json(old/'attempt-1/request.json',request)
        recovery.RECOVERY_MAP[str(new.resolve())]=old
        client=recovery.RecoveringClient(None,new/'api-calls')
        client.initialize()
        self.assertEqual(len(list((new/'api-calls').glob('call-*.json'))),1)
        self.assertEqual(json.loads((new/'api-calls/call-01.json').read_text())['status'],'interrupted_unknown')


if __name__=='__main__':
    unittest.main()
