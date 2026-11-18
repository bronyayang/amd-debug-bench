import copy
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import bench
import harness
from ablation import experiment as e
from ablation import runner, suite

SOURCE='extern "C" int bench_launch() { return 0; }\nextern "C" int bench_workspace_bytes() { return 0; }'
GOOD=f'```cpp\n{SOURCE}\n```'


class InputTests(unittest.TestCase):
    def test_only_failure_report_differs_between_single_response_inputs(self):
        files={n:n+'_marker' for n in harness.PACKAGE_FILES}
        absent=e.messages(files,'no_report');present=e.messages(files,'one_response')
        self.assertNotIn('failure.json_marker',str(absent))
        self.assertIn('failure.json_marker',str(present))
        self.assertEqual(absent[1]['content'],present[1]['content'].split('\n\n--- failure.json ---')[0])
        self.assertNotIn('TASK.md_marker',str(absent))
        self.assertNotIn('visible-test tool',str(absent))
        for name in ('contract.json','device.json','kernel.hip'):
            self.assertIn(name+'_marker',str(absent))

    def test_registry_installation_preserves_originals_and_hashes(self):
        from cases import CASES as original
        from challenge.cases import CASES as pipelines
        old=bench.CASES;files=bench.SOURCE_FILES;isolated=bench.run_isolated
        digest={c:bench.definition_digest(c) for c in original}
        try:
            runner.install();runner.install()
            self.assertEqual(len(bench.CASES),81)
            self.assertEqual(len(original),72);self.assertEqual(len(pipelines),9)
            self.assertEqual(digest,{c:bench.definition_digest(c) for c in original})
            self.assertEqual(len(bench.SOURCE_FILES),len(set(bench.SOURCE_FILES)))
        finally:bench.CASES=old;bench.SOURCE_FILES=files;bench.run_isolated=isolated

    def test_complete_balanced_reproducible_schedule(self):
        models=[{'id':m} for m in suite.MODELS];jobs=suite.schedule(models)
        self.assertEqual(len(jobs),972)
        self.assertEqual(jobs,suite.schedule(models))
        self.assertEqual(len({tuple(sorted(j.items())) for j in jobs}),972)
        for cid in runner.CASES:self.assertEqual(sum(j['case_id']==cid for j in jobs),12)

    def test_all_frozen_packages_match_published_benchmark(self):
        self.assertEqual(len(suite.load_tasks()),81)


class PolicyTests(unittest.TestCase):
    def exercise(self,condition,contents,outcomes):
        events=[];requests=[]
        class Client:
            def complete(self,messages,max_tokens):
                requests.append(copy.deepcopy(messages));events.append('model')
                return dict(content=contents[len(requests)-1],usage={})
        def evaluate(cid,source,path,split):
            events.append(split)
            return dict(status='executed',passed=outcomes.pop(0),source_sha256=bench.digest(source))
        files={n:'sentinel_'+n for n in harness.PACKAGE_FILES}
        with tempfile.TemporaryDirectory() as tmp,patch.object(harness,'passed',side_effect=lambda r,*a:r.get('passed',False)),patch.object(harness,'visible_feedback',return_value={'status':'visible_only'}):
            result=e.run_episode('ch001',files,condition,Client(),evaluate,Path(tmp)/'episode')
        return result,events,requests

    def test_no_report_runs_exactly_one_model_call(self):
        result,events,requests=self.exercise('no_report',[GOOD],[True])
        self.assertEqual(events,['model','all']);self.assertTrue(result['success'])
        self.assertNotIn('sentinel_failure.json',str(requests))

    def test_hidden_scoring_after_last_call_and_regression_retained(self):
        result,events,requests=self.exercise('self_review',[GOOD,GOOD,GOOD],[False,True])
        self.assertEqual(events,['model','model','model','all','all'])
        self.assertTrue(result['regressed']);self.assertFalse(result['success'])
        for r in requests[1:]:self.assertEqual(r[-1]['content'],e.SELF_REVIEW)

    def test_feedback_visible_stop_and_recovery(self):
        result,events,requests=self.exercise('feedback',[GOOD,GOOD],[False,True,True])
        self.assertEqual(events,['model','visible','model','visible','all'])
        self.assertTrue(result['success']);self.assertFalse(result['first_response_success'])
        self.assertIn('visible_only',requests[-1][-1]['content'])

    def test_invalid_last_response_does_not_fall_back(self):
        result,events,_=self.exercise('self_review',[GOOD,GOOD,'bad'],[True])
        self.assertTrue(result['regressed']);self.assertEqual(result['final_status'],'no_valid_patch')


if __name__=='__main__':unittest.main()
