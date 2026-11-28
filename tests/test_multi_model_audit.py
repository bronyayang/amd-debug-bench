import copy
import json
from pathlib import Path
import tempfile
import unittest

import bench
import harness
from ablation import experiment
from ablation.runner import CASES, install
from multi_model.audit import audit_episode
from multi_model.journal import Journal


class AuditTests(unittest.TestCase):
    def setUp(self):
        install()
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)
        self.files = {name: 'fixture' for name in harness.PACKAGE_FILES}
        self.path = self.folder / 'result.json'

    def create_episode(self, condition='one_response', budget=16384):
        class Client:
            def complete(self, messages, max_tokens):
                return {'content': '```cpp\nvoid candidate_kernel() {}\n```', 'usage': {}}

        def evaluate(cid, candidate, output, split):
            trial = dict(passed=True, checks=dict(exact_output=True, output_guards=True,
                         inputs_unchanged=True), mismatch_count=0, first_mismatches=[], output_sha256='fixed')
            subsets = ['visible', 'heldout'] if split == 'all' else [split]
            tests = [dict(test_id=f'{s}-{i+1:02d}', shape=[64], passed=True, stable=True,
                          trials=[copy.deepcopy(trial) for _ in range(3)])
                     for s in subsets for i in range(len(CASES[cid][s]))]
            result = dict(status='executed', case_id=cid, source_sha256=bench.digest(candidate),
                          evaluator_slot=0, tests=tests)
            bench.write_json(output.with_name(output.stem + '.transport-1.json'), result)
            return result

        experiment.run_episode('amd001', self.files, condition,
            Journal(Client(), self.folder / 'api-calls', delay=0), evaluate, self.folder, max_tokens=budget)

    def check(self, budget=16384):
        return audit_episode(self.path, {'amd001': self.files}, budget)

    def test_valid_episode_and_separate_budget(self):
        self.create_episode(budget=4096)
        self.assertTrue(self.check(4096)['success'])
        with self.assertRaises(AssertionError):
            self.check(16384)

    def test_edited_patch_is_detected(self):
        self.create_episode()
        (self.folder / 'final.hip').write_text('void candidate_kernel() { int changed = 1; }\n')
        with self.assertRaises(AssertionError):
            self.check()

    def test_missing_gpu_repeat_is_detected_even_when_score_is_true(self):
        self.create_episode()
        p = self.folder / 'final.json'
        value = json.loads(p.read_text())
        value['tests'][0]['trials'].pop()
        for name in ['final.json', 'final.transport-1.json']:
            bench.write_json(self.folder / name, value)
        with self.assertRaises(AssertionError):
            self.check()

    def test_hidden_feedback_injection_is_detected(self):
        self.create_episode('feedback')
        p = self.folder / 'attempt-1/feedback.json'
        value = json.loads(p.read_text())
        value['hidden_test_answer'] = 42
        bench.write_json(p, value)
        with self.assertRaises(AssertionError):
            self.check()

    def test_extra_completed_response_is_detected(self):
        self.create_episode()
        p = next(self.folder.glob('api-calls/*/call-01.json'))
        (p.parent / 'call-02.json').write_bytes(p.read_bytes())
        with self.assertRaises(AssertionError):
            self.check()

    def test_extra_transport_attempts_are_detected(self):
        self.create_episode()
        p = next(self.folder.glob('api-calls/*/call-01.json'))
        record = json.loads(p.read_text())
        record.update(status='api_error', error='fixture failure')
        for n in range(2, 5):
            bench.write_json(p.parent / f'call-{n:02d}.json', record)
        with self.assertRaises(AssertionError):
            self.check()


if __name__ == '__main__':
    unittest.main()
