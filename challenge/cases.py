"""Author-only definitions. Challenge packages never include this module."""
from pathlib import Path
from operator_cases import COMMON, test

HERE = Path(__file__).resolve().parent
CASES = {}


def add(cid, pipeline, edits, explanation, tier, configs, fails, contract, sources):
    healthy = (HERE/'sources'/f'{pipeline}.hip').read_text()
    faulty = healthy
    for old, new, count in edits:
        assert faulty.count(old) == count, (cid, old)
        faulty = faulty.replace(old, new)
    tests = [test(p, 3100+i*97, fails(p, extra), **extra)
             for i, (p, extra) in enumerate(configs)]
    CASES[cid] = dict(backend='operator', source=healthy, mutation=(healthy, faulty),
        family=pipeline, mechanism=cid, context=contract['operation'],
        operation=contract['operation'], aux_contract=contract['tensors'],
        row_width=0, dtype='mixed', explanation=explanation, proposed_tier=tier,
        source_url=sources[0], related_sources=sources,
        evidence_scope='Authored pipeline adaptation; not a verbatim upstream reproduction.',
        runtime_module='native_runtime', input_module='challenge.data',
        reference_files=['challenge/data.py', 'native_runtime.py'],
        visible=tests[:4], heldout=tests[4:],
        contract=dict(COMMON, **contract, case_id=cid, dtype='mixed',
                      workspace='256-byte aligned; unspecified contents; size queried from candidate.'))


ATTENTION = dict(operation='Strided masked attention with FP16 probabilities and output, plus FP32 log-sum-exp.',
    parameters=['M','N','D','V','Q row stride','K row stride','value row stride',
                'causal (0/1)','left window (0=unbounded)','absolute position of first query'],
    tensors='x=FP16 Q[M,qs], y=FP16 K[N,ks], z=FP16 V[N,vs], each physically padded. '
    'Only D or V logical columns participate. Logical dimensions are 1..256, strides >= logical widths. '
    'score[r,t]=dot(Q[r],K[t])/sqrt(D). For causal=1 accept t<=start+r, and if window>0 also t>start+r-window. '
    'For causal=0 accept all keys. Normalize accepted scores, then round probabilities to FP16 before multiplying V. '
    'Empty rows produce zero output and LSE=-infinity. out is a byte allocation: FP16 result[M,V] at offset 0; '
    'FP32 LSE[M] at align_up(2*M*V,4). Input padding has no semantic meaning.',
    comparison='Attention abs(error)<=0.001+0.002*abs(reference); LSE abs(error)<=0.0002+0.0001*abs(reference), '
    'with matching -infinity for empty rows. NaNs never pass.')
A = [([7,33,17,19,24,24,24,0,0,0],{}),([3,16,16,16,16,16,16,0,0,0],dict(pattern='zero')),
     ([17,65,33,17,40,48,24,1,37,32],{}),([4,31,19,9,24,24,16,1,0,-2],{}),
     ([3,97,47,31,56,64,40,0,0,0],{}),([19,129,32,33,40,40,48,1,64,110],{}),
     ([1,17,7,3,8,8,8,0,0,0],{}),([2,64,64,16,64,72,24,0,0,0],{}),
     ([13,113,63,47,72,72,56,1,17,75],{}),([7,15,9,17,16,16,24,1,5,5],{}),
     ([9,35,31,33,40,40,40,1,1,-12],{}),([2,255,80,65,88,96,72,0,0,0],{}),
     ([5,48,17,7,24,24,8,0,0,0],{}),([2,131,48,31,56,56,32,1,0,129],{})]
add('ch001','attention',[
    ('av[j]=a[ar][ac^((ar&3)*4)];','av[j]=a[ar][ac];',2),
    ('bv[j]=b[br][bc^((br&3)*4)];','bv[j]=b[br][bc];',2)],
    'LDS swizzled tile producers disagree with both MFMA operand consumers.', 'L3', A,
    lambda p,e:e.get('pattern')!='zero' and not(p[7] and p[9]+p[0]<=0), ATTENTION,
    ['https://github.com/ROCm/rocWMMA/pull/501', 'https://github.com/ROCm/composable_kernel/pull/3564'])
add('ch002','attention',[
    ('for(int c=threadIdx.x;c<p.ps;c+=128)','for(int c=threadIdx.x;c<p.n;c+=128)',1),
    ('prob[row*p.ps+c]=','prob[row*p.n+c]=',1)],
    'Probability producer uses a packed row pitch while the MFMA consumer uses a padded pitch.', 'L3', A,
    lambda p,e:p[0]>1 and p[1]%16!=0, ATTENTION,
    ['https://github.com/ROCm/aiter/pull/1631'])
add('ch003','attention',[
    ('for(int delta=32;delta;delta/=2)','for(int delta=16;delta;delta/=2)',2),
    ('__shfl_xor(x,delta,64)','__shfl_xor(x,delta,32)',2)],
    'CUDA-width subgroup reductions omit half of each AMD wave in the two-wave softmax.', 'L2', A,
    lambda p,e:p[1]>32 and (not p[7] or p[9]+p[0]>32) and not(p[7] and p[8]==1 and p[9]+p[0]<=0), ATTENTION,
    ['provenance/source_audit.json'])

GEMM = dict(operation='Grouped strided BF16 GEMM with split-K execution and FP32 residual epilogue.',
    parameters=['groups','M','N','base K','extra K for odd groups','K tile in {16,32,64}',
                'requested splits (1..16)','A transposed (0/1)','B transposed (0/1)','physical row padding','4*alpha','4*beta'],
    tensors='Group g has K=baseK+(g%2)*extraK. x concatenates physical BF16 A groups, '
    'y concatenates physical BF16 B groups. A is [M,K+pad] or [K,M+pad] when transposed; '
    'B is [K,N+pad] or [N,K+pad] when transposed. Only the logical matrices participate. '
    'z and out are contiguous FP32 [groups,M,N]. out[g]=alpha*(A_g @ B_g)+beta*z[g]. '
    'Dimensions are positive, groups<=8, M,N<=128, K<=512, padding 0..32. Splits are an execution option '
    'and must not change the operation, including when some partitions are empty.',
    comparison='FP32 abs(error)<=0.0005+0.0002*abs(reference). NaNs never pass.')
G = [([3,17,19,37,26,16,4,0,1,3,4,4],{}),([2,16,16,32,0,16,2,0,0,0,0,4],{}),
     ([4,31,17,65,31,32,3,1,0,5,2,-4],{}),([1,7,33,7,0,16,12,1,1,7,4,0],{}),
     ([5,19,35,111,17,64,5,1,1,9,-4,2],{}),([3,33,31,128,64,32,4,0,0,0,8,4],{}),
     ([2,47,9,17,40,16,8,0,1,11,4,-8],{}),([3,2,3,5,4,16,16,1,0,1,4,4],{}),
     ([4,16,48,64,0,16,4,1,1,0,2,2],{}),([3,65,17,31,2,32,1,0,0,8,4,0],{}),
     ([2,9,7,81,14,32,7,1,0,3,0,4],{}),([3,17,19,16,0,16,1,0,1,0,4,4],dict(pattern='zero')),
     ([3,7,11,257,14,64,6,0,1,5,4,1],{}),([4,35,33,129,63,32,5,1,1,2,-2,-4],{})]
add('ch004','gemm',[
    ('int previous=p.k0+(g%2)*p.delta;','int previous=p.k0;',1)],
    'Variable-K group descriptors accumulate A/B physical offsets using the base shape instead of each prior group.', 'L3', G,
    lambda p,e:p[0]>2 and p[4]>0 and p[10]!=0 and e.get('pattern')!='zero', GEMM,
    ['https://github.com/ROCm/composable_kernel/pull/3466'])
add('ch005','gemm',[
    ('int extent=((blocks+p.splits-1)/p.splits)*p.tile;','int extent=(d.k+p.splits-1)/p.splits;',1)],
    'Untiled split origins overlap full MFMA K tiles; global tail masking does not prevent interior duplicate contributions.', 'L3', G,
    lambda p,e:p[6]>1 and p[10]!=0 and e.get('pattern')!='zero' and any(((p[3]+(g%2)*p[4]+p[6]-1)//p[6])%p[5] for g in range(p[0])), GEMM,
    ['https://github.com/ROCm/aiter/pull/7637'])
add('ch006','gemm',[
    ('int row=r0+(lane/16)*4+j,col=c0+lane%16;','int row=r0+lane%16,col=c0+(lane/16)*4+j;',1)],
    'MFMA accumulator ownership is interpreted as its transpose before the split-K merge and residual epilogue.', 'L2', G,
    lambda p,e:p[10]!=0 and e.get('pattern')!='zero', GEMM,
    ['https://github.com/ROCm/rocWMMA/pull/501'])

NORM = dict(operation='Residual layer normalization followed by dynamic INT8 quantization and an FP16 normalized output.',
    parameters=['rows (1..32)','logical columns (1..4096)','physical input row stride (multiple of 8, >=ceil(cols/8)*8)',
                'input format (0=FP16,1=BF16)','epsilon in units of 1e-6 (positive)'],
    tensors='x and y are the selected 16-bit format [rows,stride]. z is FP32 gamma[cols] followed by beta[cols]. '
    'For each logical row let u=float32(x)+float32(y), mean=mean(u), variance=mean((u-mean)^2). '
    'h=round_FP16((u-mean)/sqrt(variance+epsilon)*gamma+beta). scale=float32(max(abs(h))/127), or 1 for a zero row. '
    'q=clamp(round_nearest_even(float32(h/scale)),-127,127). out stores INT8 q[rows,cols] at offset 0, '
    'FP32 scale[rows] at S=align_up(rows*cols,4), and FP16 h[rows,cols] at S+4*rows. '
    'Only logical columns affect normalization or quantization; input padding is unspecified.',
    comparison='INT8 absolute error<=1 to allow boundary rounding variation; FP16 h abs(error)<=0.002+0.002*abs(reference); '
    'FP32 scale abs(error)<=0.00003+0.0002*abs(reference). NaNs never pass.')
N = [([3,513,520,0,10],{}),([2,64,64,1,10],dict(pattern='zero')),
     ([5,1025,1040,1,100],{}),([1,127,128,0,1],{}),
     ([7,257,264,1,10],{}),([2,2051,2064,0,10],{}),([4,511,512,1,50],{}),
     ([3,65,80,0,5],{}),([1,33,40,1,10],{}),([3,4093,4096,1,1],{}),
     ([2,1024,1040,0,100],{}),([4,17,24,0,10],dict(pattern='zero')),
     ([3,255,256,1,10],{}),([2,769,784,0,50],{})]
add('ch007','norm',[
    ('for(int d=32;d;d/=2) x+=__shfl_xor(x,d,64);','for(int d=16;d;d/=2) x+=__shfl_xor(x,d,32);',1)],
    'Vectorized statistics use 32-lane reductions before the four-wave block reduction, losing upper-half partial moments.', 'L3', N,
    lambda p,e:p[1]>256 and e.get('pattern')!='zero', NORM,
    ['provenance/source_audit.json', 'https://github.com/ROCm/aiter/pull/6677'])
add('ch008','norm',[
    ('col<p.pitch;col+=256','col<p.cols;col+=256',1),
    ('work[row*p.pitch+col]=_Float16(value);','work[row*p.cols+col]=_Float16(value);',1)],
    'Packed normalization output is consumed as padded rows by scale reduction and quantization.', 'L3', N,
    lambda p,e:p[0]>1 and p[1]%32!=0, NORM,
    ['https://github.com/ROCm/aiter/pull/6598'])
add('ch009','norm',[
    ('int address=(lane^d)*int(sizeof(float));','int address=(lane^d);',1)],
    'ds_bpermute takes a byte address; element indices corrupt both wave and block quantization maxima.', 'L2', N,
    lambda p,e:e.get('pattern')!='zero', NORM,
    ['provenance/source_audit.json'])
