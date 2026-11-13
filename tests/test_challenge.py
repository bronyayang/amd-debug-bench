import copy
import math
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from challenge.data import make_inputs
from challenge import experiment as e


class ReferenceTests(unittest.TestCase):
    def test_attention_empty_rows_and_stride_invariance(self):
        test=dict(params=[3,7,5,3,8,8,8,1,0,-5],seed=12)
        result=make_inputs('ch001',test)
        self.assertEqual(result['outputs'][0]['values'],[0.]*9)
        self.assertEqual(result['outputs'][1]['values'],[-math.inf]*3)
        test['params'][7]=0
        packed=make_inputs('ch001',test)
        padded=copy.deepcopy(test);padded['params'][4:7]=[24,32,16]
        padded['padding_value']=-81
        self.assertEqual(packed['outputs'],make_inputs('ch001',padded)['outputs'])

    def test_gemm_independent_of_storage_and_partition(self):
        test=dict(params=[3,3,5,7,2,16,1,0,0,0,2,-4],seed=11)
        first=make_inputs('ch004',test)
        test['params'][5:10]=[32,9,1,1,11]
        self.assertEqual(first['outputs'],make_inputs('ch004',test)['outputs'])

    def test_normalization_padding_is_nonlogical(self):
        test=dict(params=[2,17,24,1,10],seed=17)
        first=make_inputs('ch007',test)
        test['params'][2]=48;test['padding_value']=-32
        self.assertEqual(first['outputs'],make_inputs('ch007',test)['outputs'])
        test['pattern']='zero'
        result=make_inputs('ch007',test)
        self.assertEqual(result['outputs'][0]['values'],[0]*34)
        self.assertEqual(result['outputs'][1]['values'],[1.]*2)


SOURCE='extern "C" int bench_launch() { return 0; }\nextern "C" int bench_workspace_bytes() { return 0; }'


class PolicyTests(unittest.TestCase):
    def run_policy(self,condition,contents,results):
        events=[];requests=[];parent=self
        class Client:
            def complete(self,messages,max_tokens):
                requests.append(copy.deepcopy(messages));events.append('model')
                return dict(content=contents[len(requests)-1],usage=dict(prompt_tokens=1,completion_tokens=1))
        def evaluate(cid,source,path,split):
            events.append(split)
            return dict(status='executed',passed=results.pop(0),source_sha256=e.bench.digest(source))
        files={name:'task' for name in e.harness.PACKAGE_FILES}
        with tempfile.TemporaryDirectory() as tmp,patch.object(e.harness,'passed',side_effect=lambda r,*a:r.get('passed',False)),patch.object(e.harness,'visible_feedback',return_value={'status':'diagnostic_marker'}):
            result=e.run_episode('ch001',files,condition,Client(),evaluate,Path(tmp)/'episode')
        return result,events,requests

    def test_self_review_gets_no_execution_or_formatting_feedback(self):
        result,events,requests=self.run_policy('self_review',['malformed',f'```cpp\n{SOURCE}\n```',f'```cpp\n{SOURCE}\n```'],[True])
        self.assertEqual(events,['model','model','model','all'])
        for messages in requests[1:]:self.assertEqual(messages[-1]['content'],e.SELF_REVIEW)
        self.assertTrue(result['success']);self.assertFalse(result['first_response_success'])

    def test_self_review_scores_third_even_if_first_was_correct(self):
        good=f'```cpp\n{SOURCE}\n```'
        result,events,_=self.run_policy('self_review',[good,good,'malformed'],[True])
        self.assertEqual(events,['model','model','model','all'])
        self.assertFalse(result['success']);self.assertTrue(result['regressed'])

    def test_feedback_stops_before_hidden_scoring(self):
        result,events,requests=self.run_policy('feedback',[f'```cpp\n{SOURCE}\n```'],[True,True])
        self.assertEqual(events,['model','visible','all']);self.assertEqual(len(requests),1)
        self.assertTrue(result['success'])

    def test_one_response_has_no_revision(self):
        result,events,_=self.run_policy('one_response',[f'```cpp\n{SOURCE}\n```'],[False])
        self.assertEqual(events,['model','all']);self.assertFalse(result['success'])


class JournalTests(unittest.TestCase):
    def test_completed_response_is_replayed_without_calling_provider(self):
        with tempfile.TemporaryDirectory() as tmp:
            calls=[]
            class Client:
                def complete(self,messages,max_tokens):
                    calls.append(messages)
                    return {'content':'saved','usage':{}}
            client=e.JournalClient(Client(),Path(tmp),delay=0)
            first=client.complete([],10)
            second=e.JournalClient(Client(),Path(tmp),delay=0).complete([],10)
            self.assertEqual(first,second);self.assertEqual(len(calls),1)

    def test_inflight_request_cannot_be_silently_resampled(self):
        with tempfile.TemporaryDirectory() as tmp:
            key=e.harness.fingerprint(dict(messages=[],max_tokens=10))
            e.bench.write_json(Path(tmp)/key/'call-01.json',{'status':'inflight'})
            with self.assertRaises(e.ModelError):e.JournalClient(None,Path(tmp)).complete([],10)

    def test_exhausted_transport_budget_is_preserved(self):
        with tempfile.TemporaryDirectory() as tmp:
            calls=[]
            class Client:
                def complete(self,messages,max_tokens):
                    calls.append(messages);raise e.ModelError('transport')
            client=e.JournalClient(Client(),Path(tmp),retries=1,delay=0)
            with self.assertRaises(e.ModelError):client.complete([],10)
            with self.assertRaises(e.ModelError):client.complete([],10)
            self.assertEqual(len(calls),2)


if __name__=='__main__':unittest.main()
