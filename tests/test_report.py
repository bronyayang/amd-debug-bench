"""Retries must not replace scored model failures with better outcomes."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import bench
from gateway_sweep import model_slug
import harness
from report_pilot import summarize_runs


class ReportTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def make_run(self, name, statuses):
        run = self.root/name
        results = []
        for cid, status, success in statuses:
            result = {'case_id': cid, 'condition': 'baseline', 'status': status,
                      'success': success, 'attempt_count': 1, 'attempts': [],
                      'prompt_tokens': 100, 'completion_tokens': 20, 'elapsed_seconds': 1}
            results.append(result)
            bench.write_json(run/model_slug('fixture-model')/cid/'result.json', result)
        bench.write_json(run/'config.json', {'configuration': {'cases': ['amd001', 'amd002']}})
        bench.write_json(run/'summary.json', {'errors': [], 'results': [
            {'model': 'fixture-model', 'protocol': 'chat', 'summary': harness.summarize(results, 2),
             'cases': [{k:r[k] for k in ('case_id', 'status', 'success')} for r in results]}]})
        return run

    def test_completed_failure_cannot_be_replaced_by_successful_retry(self):
        old = self.make_run('old', [('amd001', 'completed', False), ('amd002', 'completed', True)])
        new = self.make_run('new', [('amd001', 'completed', True), ('amd002', 'completed', True)])
        with self.assertRaisesRegex(ValueError, 'already scored'):
            summarize_runs([old, new], self.root/'report')

    def test_api_retry_preserves_prior_completed_failure(self):
        old = self.make_run('old', [('amd001', 'completed', False), ('amd002', 'api_error', False)])
        new = self.make_run('new', [('amd001', 'completed', True), ('amd002', 'completed', True)])
        with contextlib.redirect_stdout(io.StringIO()):
            summarize_runs([old, new], self.root/'report')
        result = json.loads((self.root/'report/summary.json').read_text())
        self.assertEqual(result['completed_model_tasks'], 2)
        self.assertEqual(result['fixed_model_tasks'], 1)
        self.assertEqual(result['api_errors_in_selected_runs'], 0)

    def test_failed_retry_retains_earlier_score_and_unresolved_api_error(self):
        old = self.make_run('old', [('amd001', 'completed', False), ('amd002', 'api_error', False)])
        new = self.make_run('new', [('amd001', 'api_error', False)])
        with contextlib.redirect_stdout(io.StringIO()):
            summarize_runs([old, new], self.root/'report')
        result = json.loads((self.root/'report/summary.json').read_text())
        self.assertEqual(result['completed_model_tasks'], 1)
        self.assertEqual(result['fixed_model_tasks'], 0)
        self.assertEqual(result['api_errors_in_selected_runs'], 1)


if __name__ == '__main__':
    unittest.main()
