import unittest
import harness
from lenient_rescore.rules import source_checks, rule_a, rule_b, classify_b

K='__global__ void candidate_kernel() {}'


class RulesTest(unittest.TestCase):
    def test_source_checks_match_original(self):
        for source in [K, 'void helper() {}', '#include <fstream>\n'+K,
                       '#include <hip/hip_runtime.h>\n'+K,
                       'void bench_launch() {}\nint bench_workspace_bytes() {return 0;}',
                       K+'/*'+'x'*128001+'*/', '#include "stdint.h"\n'+K,
                       '#include <stdint.h> // allowed\n'+K]:
            try: expected=harness.extract_kernel('```cpp\n'+source+'\n```')
            except ValueError as e:
                with self.assertRaisesRegex(ValueError, str(e).replace('(','\\(').replace(')','\\)')):source_checks(source)
            else:self.assertEqual(source_checks(source),expected)

    def test_explanation_and_kernel(self):
        r=rule_a('```cpp\nint x=0;\n```\n```C++\n'+K+'\n```')
        self.assertEqual((r['valid_count'],r['chosen_candidate_index']),(1,2))

    def test_last_primary_and_sensitivity(self):
        r=rule_a('```cpp\n'+K+'\n```\n```hip\n'+K.replace('{}','{int x=1;}')+'\n```')
        self.assertEqual([c['role'] for c in r['candidates']],['sensitivity','primary'])
        r=rule_a('```cpp\n'+K+'\n```\n```hip\n '+K+' \n```')
        self.assertFalse(r['differing_valid_candidates'])

    def test_unclosed_is_not_completed(self):
        raw=K.replace('{}','{\n int x=')
        r=rule_b('Explanation\n```cuda\n'+raw)
        self.assertTrue(r['candidates'][0]['unclosed'])
        self.assertEqual(r['candidates'][0]['source'],raw.strip()+'\n')
        self.assertEqual(classify_b('```cuda\n'+raw)['cause'],'unclosed_fence')

    def test_any_label_and_whole_response(self):
        self.assertEqual(rule_b('```cpp extra\n'+K+'\n```')['valid_count'],1)
        self.assertEqual(classify_b('```cpp extra\n'+K+'\n```')['cause'],'unrecognized_label')
        self.assertEqual(rule_b(K)['valid_count'],1)
        self.assertEqual(classify_b(K)['cause'],'no_fence')


if __name__=='__main__':unittest.main()
