"""Repair-loop behavior using synthetic responses; no LLM or GPU required."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

import bench
import harness
from model_client import ChatClient, ModelError


class FakeClient:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.requests = []

    def complete(self, messages, max_tokens):
        self.requests.append(copy.deepcopy(messages))
        response = next(self.responses)
        if isinstance(response, Exception):
            raise response
        return {'content': response, 'usage': {'prompt_tokens': 100, 'completion_tokens': 20},
                'finish_reason': 'stop'}


def report(cid, split, success=True):
    subsets = ('visible', 'heldout') if split == 'all' else (split,)
    return {'case_id': cid, 'status': 'executed', 'tests': [
        {'test_id': f'{part}-{i+1:02d}', 'passed': success, 'stable': True, 'shape': [1, 64],
         'trials': [{'passed': success, 'mismatch_count': 0 if success else 1,
                     'first_mismatches': [] if success else [{'actual': 1, 'expected': 2}],
                     'checks': {'exact_output': success, 'output_guards': True, 'inputs_unchanged': True}}]}
        for part in subsets for i in range(len(bench.CASES[cid][part]))]}


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name)/'episode'
        self.cid = 'amd001'
        self.files = {name: 'public-task-content' for name in harness.PACKAGE_FILES}
        self.code = '```cpp\n' + bench.CASES[self.cid]['source'] + '\n```'

    def run_episode(self, client, evaluator, **kwargs):
        return harness.run_episode(self.cid, self.files, None, client, evaluator, self.output, **kwargs)

    def test_feedback_repairs_and_hidden_results_never_reach_model(self):
        client = FakeClient([self.code, self.code])
        splits = []
        def evaluate(cid, candidate, output, split):
            splits.append(split)
            r = report(cid, split, len(splits) > 1)
            r['private_marker'] = 'HIDDEN_ANSWER' if split == 'all' else ''
            return r
        result = self.run_episode(client, evaluate)
        self.assertTrue(result['success'])
        self.assertEqual(splits, ['visible', 'visible', 'all'])
        self.assertEqual(len(client.requests), 2)
        self.assertIn('mismatch', json.dumps(client.requests[1]))
        self.assertNotIn('HIDDEN_ANSWER', json.dumps(client.requests))
        self.assertEqual(result['prompt_tokens'], 200)
        self.assertEqual(result['completion_tokens'], 40)

    def test_visible_pass_cannot_hide_failed_final_test(self):
        client = FakeClient([self.code])
        result = self.run_episode(client, lambda cid, c, o, s: report(cid, s, s == 'visible'))
        self.assertFalse(result['success'])
        self.assertEqual(len(client.requests), 1)

    def test_invalid_answers_consume_exact_attempt_budget(self):
        client = FakeClient(['no code'] * 3)
        def never(*args):
            self.fail('Invalid source must not execute')
        result = self.run_episode(client, never)
        self.assertFalse(result['success'])
        self.assertEqual(result['attempt_count'], 3)
        self.assertEqual(result['final_status'], 'no_valid_patch')

    def test_compiler_failure_consumes_attempt_then_can_recover(self):
        calls = []
        def evaluate(cid, c, o, split):
            calls.append(split)
            if len(calls) == 1:
                return {'status': 'process_failed', 'stderr_tail': 'unknown intrinsic', 'exit_code': 1}
            return report(cid, split)
        client = FakeClient([self.code, self.code])
        result = self.run_episode(client, evaluate)
        self.assertTrue(result['success'])
        self.assertIn('unknown intrinsic', json.dumps(client.requests[1]))

    def test_api_error_is_recorded_separately_and_not_scored_as_bug_failure(self):
        result = self.run_episode(FakeClient([ModelError('HTTP 401')]), None)
        summary = harness.summarize([result], 4)
        self.assertFalse(summary['complete'])
        self.assertEqual(summary['conditions']['baseline']['api_errors'], 1)
        self.assertIsNone(summary['conditions']['baseline']['success_rate'])
        self.assertIsNone(result['prompt_tokens'])

    def test_remote_infrastructure_error_is_not_a_kernel_failure(self):
        result = self.run_episode(FakeClient([self.code]),
                                  lambda *a: {'status': 'remote_error', 'exit_code': 255})
        self.assertEqual(result['status'], 'evaluator_error')
        summary = harness.summarize([result], 1)
        self.assertIsNone(summary['conditions']['baseline']['success_rate'])
        self.assertEqual(summary['conditions']['baseline']['evaluator_errors'], 1)

    def test_empty_or_incomplete_test_report_is_not_a_pass(self):
        r = report(self.cid, 'all')
        self.assertTrue(harness.passed(r, self.cid, 'all'))
        r['tests'] = r['tests'][:4]
        self.assertFalse(harness.passed(r, self.cid, 'all'))
        r['tests'] = []
        self.assertFalse(harness.passed(r, self.cid, 'visible'))

    def test_cannot_send_heldout_feedback(self):
        with self.assertRaisesRegex(ValueError, 'hidden test'):
            harness.visible_feedback(report(self.cid, 'all'))

    def test_reference_note_is_the_only_prompt_difference(self):
        a = harness.task_messages(self.files, None, 3)
        b = harness.task_messages(self.files, 'AMD_NOTE', 3)
        self.assertEqual(a[1:], b[1:])
        self.assertEqual(b[0]['content'], a[0]['content']+'\n\nAMD reference note:\nAMD_NOTE')

    def test_cannot_include_evaluator_files(self):
        with self.assertRaises(ValueError):
            harness.extract_kernel('```cpp\n#include "../private/answer.h"\nvoid candidate_kernel(){}\n```')

    def test_cpp_fence_labels_are_case_insensitive(self):
        self.assertEqual(harness.extract_kernel(self.code.replace('```cpp', '```C++')),
                         harness.extract_kernel(self.code))

    def test_existing_episode_is_not_overwritten(self):
        self.output.mkdir()
        with self.assertRaises(FileExistsError):
            self.run_episode(FakeClient([]), None)

    def test_endpoint_rejects_embedded_credentials(self):
        with self.assertRaises(ValueError):
            ChatClient('https://user:password@example.org/v1', 'model')


if __name__ == '__main__':
    unittest.main()
