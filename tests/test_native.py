"""Properties of the independent mixed-precision references and task export."""
import contextlib
import io
from pathlib import Path
import tempfile
import unittest

import bench
import harness
from native_cases import NATIVE_CASES
from native_data import attention, bf16, f16, make_inputs
from operator_cases import test as config


class NativeTests(unittest.TestCase):
    def test_quantization_ignores_storage_padding_and_respects_error_bound(self):
        for kind in (0, 1):
            first = make_inputs('amd057', config([3, 127, 128, kind], 71, False))
            larger = make_inputs('amd057', dict(config([3, 127, 256, kind], 71, False), suffix=-200.))
            self.assertEqual(first['outputs'], larger['outputs'])
            quant, scale = first['outputs']
            self.assertEqual(quant['dtype'], 'int8')
            self.assertEqual(scale['dtype'], 'float32')
            self.assertEqual(scale['byte_offset'] % 4, 0)
            self.assertGreaterEqual(scale['byte_offset'], len(quant['values']))
            for row in range(3):
                s = scale['values'][row]
                for col in range(127):
                    x = first['inputs']['x']['values'][row*128+col]
                    q = quant['values'][row*127+col]
                    self.assertLessEqual(abs(q*s-x), s*.501)

    def test_zero_quantization_and_distinct_storage_precision(self):
        for kind in (0, 1):
            d = make_inputs('amd057', config([2, 17, 24, kind], 91, False, pattern='zero'))
            self.assertEqual(d['outputs'][0]['values'], [0]*34)
            self.assertEqual(d['outputs'][1]['values'], [1., 1.])
        self.assertNotEqual(f16(1.003), bf16(1.003))
        self.assertEqual(bf16(1+1/256), 1.)
        self.assertEqual(bf16(1+3/256), 1+4/256)

    def test_attention_uses_fp16_probability_storage(self):
        actual = attention([0., 0.], [1., 2., 3., 4., 5., 6.], [1., 2., 4.], 1, 3, 2, 1)
        self.assertEqual(actual, [f16(f16(1/3)*7)])
        d = make_inputs('amd055', config([3, 7, 4, 5], 71, False))
        self.assertEqual({x['dtype'] for x in d['inputs'].values()}, {'float16'})
        self.assertEqual(d['output_bytes'], 3*5*2)

    def test_gemm_storage_is_bf16_with_fp32_residual_and_output(self):
        d = make_inputs('amd059', config([2, 3, 5, 4, 4, 4, 4], 91, False))
        self.assertEqual(d['inputs']['x']['dtype'], 'bfloat16')
        self.assertEqual(d['inputs']['y']['dtype'], 'bfloat16')
        self.assertEqual(d['inputs']['z']['dtype'], 'float32')
        self.assertEqual(d['outputs'][0]['dtype'], 'float32')
        self.assertEqual(len(d['inputs']['x']['values']), 3*(16+32))
        self.assertTrue(all(bf16(x) == x for x in d['inputs']['x']['values']))

    def test_native_packages_use_existing_ids_and_operator_parser(self):
        self.assertEqual(set(NATIVE_CASES), {'amd055', 'amd057', 'amd059'})
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)/'corpus'
            with contextlib.redirect_stdout(io.StringIO()):
                bench.build(root, selected=list(NATIVE_CASES))
            bench.verify_definitions(root, list(NATIVE_CASES))
            for cid in NATIVE_CASES:
                source = (root/'tasks'/cid/'kernel.hip').read_text()
                self.assertEqual(harness.extract_kernel('```cpp\n'+source+'\n```'), source)


if __name__ == '__main__':
    unittest.main()
