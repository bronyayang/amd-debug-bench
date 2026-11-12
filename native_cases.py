"""Version-two implementations of existing tasks; not additional benchmark IDs."""
from pathlib import Path
from copy import deepcopy

from operator_cases import COMMON, test
from queue_cases import QUEUE_CASES

HERE = Path(__file__).resolve().parent
NATIVE_CASES = {}


def add(cid, operation, parameters, tensors, mutation, configs, comparison):
    spec = deepcopy(QUEUE_CASES[cid])
    # The native evaluator uses each output field's declared comparison rule.
    spec.pop('tolerance', None)
    spec.update(source=(HERE/'operators'/'native'/f'{cid}.hip').read_text(),
                mutation=mutation, operation=operation, context=operation,
                aux_contract=tensors, dtype='mixed', runtime_module='native_runtime',
                input_module='native_data', reference_files=['native_data.py', 'native_runtime.py'],
                implementation_version=2,
                evidence_scope='Native mixed-precision HIP adaptation with hardware operations; not a full upstream-library build.')
    tests = [test(params, i+1 if i<4 else i+97, fails, **(extras[0] if extras else {}))
             for i, (params, fails, *extras) in enumerate(configs)]
    spec['visible'], spec['heldout'] = tests[:4], tests[4:]
    spec['contract'] = dict(COMMON, case_id=cid, operation=operation, parameters=parameters,
                            tensors=tensors, dtype='mixed', comparison=comparison,
                            workspace='256-byte aligned, with unspecified contents; size queried from candidate.')
    NATIVE_CASES[cid] = spec


add('amd055', 'Compute mixed-precision attention with FP16 inputs and probabilities, FP32 accumulation, and FP16 output.',
    ['M queries', 'N keys', 'D query/key width', 'V output width'],
    'x=Q[M,D], y=K[N,D], z=V[N,V], out[M,V]; contiguous FP16. '
    'P=round_FP16(softmax(Q K^T/sqrt(D))); out=round_FP16(P V). '
    'Dot products and softmax use FP32. Dimensions are positive and <= 256.',
    ('mask{keys.rows}', 'mask{output.cols}'),
    [([17,33,32,16],True),([16,32,32,32],False),([33,65,48,17],True),([3,15,17,33],False),
     ([31,97,64,32],True),([19,129,80,47],True),([1,17,16,1],True),([32,64,64,64],False),
     ([7,31,33,65],False),([47,113,96,19],True)],
    'FP16 output: abs(actual-reference) <= 0.001 + 0.002*abs(reference). NaNs never pass.')

add('amd057', 'Compute dynamic row scales and signed INT8 quantization from FP16 or BF16 input.',
    ['rows', 'logical columns', 'physical row stride in elements, multiple of 8 and >= ceil(cols/8)*8',
     'input format: 0=FP16, 1=BF16'],
    'x uses the selected 16-bit format, physical [rows,stride]; only columns [0,cols) are logical. '
    'y=one unused FP32; z=one unused int32. out is a byte allocation: signed INT8 q[rows,cols] at byte 0, '
    'then FP32 scales[rows] at byte align_up(rows*cols,4). '
    'scale=FP32(max(abs(logical row))/127), or 1 for a zero row. '
    'q=clamp(round_nearest_even(FP32(x/scale)),-127,127). Padding is nonlogical.',
    ('constexpr bool check_tail = true;', 'constexpr bool check_tail = false;'),
    [([3,127,128,0],True),([2,256,256,1],False),([5,513,520,1],True),([1,64,72,0],False),
     ([7,1025,1040,0],True),([3,2051,2056,1],True),([1,1,8,0],True),([4,512,520,1],False),
     ([2,255,256,1],True),([3,257,264,0],True,dict(pattern='zero'))],
    'INT8 outputs must match exactly. FP32 scales: abs(error) <= 1e-8 + 1e-6*abs(reference). NaNs never pass.')

add('amd059', 'Compute grouped BF16 GEMMs with FP32 accumulation and a FP32 residual epilogue.',
    ['groups', 'M', 'N', 'base K0', 'K1', 'K0 tile', 'additional K0 for odd groups'],
    'Group g has K=(base K0+(g%2)*delta)*K1. x concatenates row-major BF16 A_g[M,K]; '
    'y concatenates BF16 B_g[K,N]; z and out are FP32 [groups,M,N]. out_g=A_g B_g+z_g. '
    'K0 is positive and <= tile0 or an exact multiple of tile0; K1 in {1,2,4,8}; '
    'tile0*K1 is a positive multiple of 16 and <= 128. All supported groups must compute correctly.',
    ('const bool main_loop = descriptor.k0 > plan.tile0;',
     'const bool main_loop = descriptor.k0*descriptor.k1 > plan.tile0;'),
    [([3,17,19,4,4,4,4],True),([2,32,17,8,4,4,4],False),([4,19,33,2,8,4,2],True),([3,16,32,16,1,16,16],False),
     ([5,31,17,8,2,8,16],True),([2,7,35,1,8,4,3],True),([3,33,31,16,8,8,16],False),
     ([2,19,21,8,1,16,8],False),([2,47,33,16,4,16,16],True),([1,17,65,64,4,16,0],False)],
    'FP32 output: abs(actual-reference) <= 0.0002 + 0.0001*abs(reference). NaNs never pass.')
