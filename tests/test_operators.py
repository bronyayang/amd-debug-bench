"""Independent small references and operator ABI/package integration checks."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import bench
import harness
from operator_cases import OPERATOR_CASES, test as config
from operator_data import bf16, make_operator_inputs
from operator_runtime import json_number


class OperatorTests(unittest.TestCase):
    def generated(self, cid, params, values):
        with patch('operator_data.random.Random') as random:
            random.return_value.randrange.side_effect = [int(v*4) for v in values]
            return make_operator_inputs(cid,config(params,1,True))

    def test_matrix_reference_and_transposed_storage(self):
        a,b,c,out,shape=self.generated('amd050',[2,2,2,1,1,8,-4,1],range(1,9+4))
        self.assertEqual(a,[1,3,2,4])
        self.assertEqual(b,[5,7,6,8])
        self.assertEqual(c,[9,10,11,12])
        self.assertEqual(out,[29,34,75,88])
        self.assertEqual(shape,[2,2])

    def test_routed_reference_sums_distinct_experts(self):
        x,w,routes,out,_=self.generated('amd051',[1,2,1,1,8],[2,3,5])
        self.assertEqual(routes,[0.25,0.5])
        self.assertEqual(out,[6.5])

    def test_gated_reference_ignores_physical_padding(self):
        for layout in (0,1):
            x,w,down,out,_=self.generated('amd052',[1,1,1,2,1,layout,32],[2,1,3,4])
            self.assertEqual(down,[4,0])
            self.assertEqual(out,[48])

    def test_bf16_ties_round_to_even(self):
        for sign in (1,-1):
            self.assertEqual(bf16(sign*(1+1/256)),sign*1)
            self.assertEqual(bf16(sign*(1+3/256)),sign*(1+4/256))

    def test_scan_reference_excludes_current_element(self):
        x,y,_,out,_=make_operator_inputs('amd054',config([5],1,True))
        self.assertEqual(x,[1,4,0,3,6])
        self.assertEqual([v-base for v,base in zip(out,y)],[0,1,5,5,8])

    def test_operator_subset_build_and_patch_parser(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)/'corpus'
            with contextlib.redirect_stdout(io.StringIO()):
                bench.build(root,selected=list(OPERATOR_CASES))
            manifest=json.loads((root/'manifest.json').read_text())
            self.assertEqual(manifest['inventory']['candidate_cases'],6)
            self.assertEqual(bench.select_root_cases(root,None),list(OPERATOR_CASES))
            bench.verify_definitions(root,list(OPERATOR_CASES))
            for cid in OPERATOR_CASES:
                contract=json.loads((root/'tasks'/cid/'contract.json').read_text())
                self.assertIn('bench_launch',contract['signature'])
                self.assertNotIn('source_url',contract)
                source=(root/'tasks'/cid/'kernel.hip').read_text()
                self.assertEqual(harness.extract_kernel('```cpp\n'+source+'\n```'),source)

    def test_nonfinite_diagnostics_are_json_compatible(self):
        self.assertEqual(json_number(float('nan')),'NaN')
        self.assertEqual(json_number(float('-inf')),'-Infinity')
        json.dumps([json_number(float('nan'))],allow_nan=False)

    def test_scan_model_evaluation_repeats_the_gpu_check(self):
        with patch('bench.run_isolated',return_value={}) as run:
            harness.Evaluator(Path('/tmp'))('amd054',Path('patch.hip'),Path('report.json'),'all')
            self.assertEqual(run.call_args.args[-1],5)

    def test_operator_scoring_requires_workspace_guards(self):
        from test_harness import report
        value=report('amd049','all')
        self.assertFalse(harness.passed(value,'amd049','all'))
        for t in value['tests']:
            for trial in t['trials']:
                trial['checks']['workspace_guards']=True
        self.assertTrue(harness.passed(value,'amd049','all'))
        value['tests'][-1]['trials'][0]['checks']['workspace_guards']=False
        self.assertFalse(harness.passed(value,'amd049','all'))


if __name__=='__main__': unittest.main()
