import unittest
from ablation.report import patch_metrics, without_comments, tokens, summarize, submission_issue


class PatchTests(unittest.TestCase):
    def test_empty_token_limited_response_differs_from_invalid_code_format(self):
        self.assertEqual(submission_issue({'content':'','finish_reason':'length'}),'empty_at_output_limit')
        self.assertEqual(submission_issue({'content':'I fixed it.','finish_reason':'stop'}),'invalid_submission')
        self.assertIsNone(submission_issue({'content':'```cpp\nvoid candidate_kernel() {}\n```','finish_reason':'stop'}))

    def test_recovery_breakdown_distinguishes_submission_and_numerical_failures(self):
        rows=[dict(success=True,first_response_success=False,regressed=False,attempts=3,
                   visible_pass_hidden_fail=False,failure=None,first_failure_kind=kind)
              for kind in ['empty_at_output_limit','numerical','invalid_submission']]
        result=summarize(rows)
        self.assertEqual(result['recovered'],3)
        self.assertEqual(result['recoveries_by_initial_failure'],
                         {'empty_at_output_limit':1,'numerical':1,'invalid_submission':1})

    def test_instruction_name_in_comment_does_not_hide_removal(self):
        before='out = __builtin_amdgcn_ds_bpermute(index, x);\n'
        after='// replace __builtin_amdgcn_ds_bpermute\nout = x[index];\n'
        result=patch_metrics(before,before,after)
        self.assertEqual(result['removed_features'],['ds_bpermute'])

    def test_inline_assembly_and_literals_are_preserved(self):
        code='asm("v_mfma_f32_16x16x4f32"); // explanatory comment\n'
        self.assertIn('"v_mfma_f32_16x16x4f32"',without_comments(code))
        self.assertNotIn('explanatory',without_comments(code))
        self.assertNotEqual(tokens('"a b"'),tokens('"ab"'))

    def test_repair_outside_injected_lines_is_reported(self):
        faulty='int lanes=32;\nint x=1;\n'
        healthy='int lanes=64;\nint x=1;\n'
        fixed='int lanes=64;\nint x=2;\n'
        result=patch_metrics(faulty,healthy,fixed)
        self.assertEqual(result['changed_original_lines_at_injection'],1)
        self.assertEqual(result['changed_original_lines_outside_injection'],1)
        self.assertFalse(result['matches_healthy_tokens'])
        self.assertTrue(patch_metrics(faulty,healthy,'int lanes = 64; // repair\nint x=1;')['matches_healthy_tokens'])

    def test_recoveries_and_regressions_are_distinct(self):
        rows=[dict(success=True,first_response_success=False,regressed=False,attempts=2,
                   visible_pass_hidden_fail=False,failure=None),
              dict(success=False,first_response_success=True,regressed=True,attempts=3,
                   visible_pass_hidden_fail=True,failure='numerical')]
        result=summarize(rows)
        self.assertEqual((result['recovered'],result['regressed'],result['passed']),(1,1,1))


if __name__=='__main__':unittest.main()
