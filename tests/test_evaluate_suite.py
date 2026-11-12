"""Transport failures must not create extra repair chances or erase failures."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from evaluate_suite import RecordedClient, EvaluatorPool
from model_client import ModelError
from report_evaluation import summarize_rows


class EvaluationTests(unittest.TestCase):
    def test_api_retry_preserves_identical_request_and_unknown_usage(self):
        class Client:
            calls = []
            def complete(self, messages, max_tokens):
                self.calls.append((messages, max_tokens))
                if len(self.calls) == 1:
                    raise ModelError('Model endpoint returned HTTP 429.')
                return {'content': 'repair', 'usage': {'prompt_tokens': 11, 'completion_tokens': 3}}
        with tempfile.TemporaryDirectory() as temp:
            client=Client()
            response=RecordedClient(client,Path(temp),delay=0).complete([{'role':'user','content':'task'}],16384)
            self.assertEqual(response['content'],'repair')
            self.assertEqual(client.calls[0],client.calls[1])
            calls=[json.loads(p.read_text()) for p in sorted(Path(temp).glob('*.json'))]
            self.assertEqual(calls[0]['request_sha256'],calls[1]['request_sha256'])
            self.assertIsNone(calls[0]['usage'])
            self.assertTrue(calls[0]['possibly_billed'])

    def test_persistent_api_failure_is_bounded(self):
        class Client:
            count=0
            def complete(self,*args):
                self.count+=1
                raise ModelError('Unavailable')
        with tempfile.TemporaryDirectory() as temp:
            client=Client()
            with self.assertRaises(ModelError):
                RecordedClient(client,Path(temp),delay=0).complete([],16384)
            self.assertEqual(client.count,3)
            self.assertEqual(len(list(Path(temp).glob('*.json'))),3)

    def test_gpu_retry_keeps_failed_execution_and_releases_slot(self):
        values=iter([{'status':'remote_error'}, {'status':'executed','tests':[{'passed':False}]}])
        with tempfile.TemporaryDirectory() as temp, patch('evaluate_suite.RemoteEvaluator') as evaluator, patch('evaluate_suite.time.sleep'):
            evaluator.return_value.side_effect=lambda *args:next(values)
            pool=EvaluatorPool([['worker']])
            result=pool('amd001',Path(temp)/'kernel.hip',Path(temp)/'visible.json','visible')
            self.assertEqual(evaluator.return_value.call_count,2)
            self.assertFalse(result['tests'][0]['passed'])
            self.assertEqual(pool.available.qsize(),1)
            self.assertEqual(len(list(Path(temp).glob('*.transport-*.json'))),2)

    def test_metrics_retain_unsuccessful_repairs_and_exclude_api_errors(self):
        base=dict(status='completed',success=False,first_attempt_success=False,
            visible_pass_hidden_fail=False,visible_pass_final_execution_failure=False,
            attempts=3,prompt_tokens=100,completion_tokens=30,api_error_calls=0,unknown_usage_calls=0)
        rows=[base,dict(base,success=True,attempts=2),dict(base,status='api_error',api_error_calls=3,unknown_usage_calls=3)]
        summary=summarize_rows(rows)
        self.assertEqual(summary['recorded'],3)
        self.assertEqual(summary['completed'],2)
        self.assertEqual(summary['successful'],1)
        self.assertEqual(summary['first_attempt_successful'],0)
        self.assertEqual(summary['mean_attempts'],2.5)
        self.assertEqual(summary['unknown_usage_calls'],3)


if __name__=='__main__':
    unittest.main()
