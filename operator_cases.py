"""Author-only operator task definitions. Sources and answers are not agent inputs."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def test(params, seed, fails, *, pattern='mixed', offset=0, poison=255):
    return dict(params=params, seed=seed, faulty_should_fail=fails,
                pattern=pattern, workspace_offset=offset, workspace_poison=poison)


COMMON = {
    'signature': 'size_t bench_workspace_bytes(const int64_t* p); int bench_launch(const void* x, const void* y, const void* z, void* out, void* workspace, const int64_t* p, hipStream_t stream);',
    'launch': 'bench_launch receives device arrays and a host parameter array. It enqueues the operation on the supplied HIP stream. Return a HIP error code (0 on success).',
    'requirements': [
        'Preserve the exported ABI, complete GPU implementation and stream ordering. Modify only kernel.hip.',
        'Write every logical output. Do not change inputs or write outside output/workspace allocations.',
        'The workspace size query must cover every byte touched, including any internal padding. Workspace contents are unspecified on entry.',
        'Alternative correct algorithms are allowed. No latency threshold is imposed in this cohort.',
    ],
    'comparison': 'Exact equality for the supplied exactly representable dyadic inputs; finite output required. General operation semantics are specified below.',
}


def case(cid, operation, parameters, tensors, mutation, source_url, explanation,
         visible, heldout, family, tier, dtype='float64', intermittent=False, scope='HIP adaptation'):
    return dict(backend='operator', source=(HERE/'operators'/'healthy'/f'{cid}.hip').read_text(),
                mutation=mutation, family=family, mechanism=cid, context=operation,
                operation=operation, aux_contract=tensors, row_width=0, dtype=dtype,
                explanation=explanation, source_url=source_url, proposed_tier=tier,
                evidence_scope=scope, intermittent=intermittent,
                visible=visible, heldout=heldout,
                contract=dict(COMMON, case_id=cid, operation=operation, parameters=parameters,
                              tensors=tensors, dtype=dtype,
                              workspace='Arbitrary byte alignment for amd054; 256-byte aligned otherwise. Size is queried from the candidate.'))


OPERATOR_CASES = {
    'amd049': case('amd049', 'Compute C_out = alpha * (A @ B) + beta * C with configurable split-K execution.',
        ['M', 'N', 'K', 'K tile in {8,16,32,64,256}', 'requested splits >= 1', '4*alpha', '4*beta'],
        'x=A[M,K], y=B[K,N], z=C[M,N], out[M,N]; row-major float64. Dimensions are positive.',
        ('    const int blocks = (plan.k + plan.tile_k - 1) / plan.tile_k;\n'
         '    const int blocks_per_split = (blocks + plan.split_count - 1) / plan.split_count;\n'
         '    plan.split_length = blocks_per_split * plan.tile_k;\n'
         '    plan.split_count = (plan.k + plan.split_length - 1) / plan.split_length;',
         '    plan.split_length = (plan.k + plan.split_count - 1) / plan.split_count;'),
        'https://github.com/ROCm/aiter/pull/7637',
        'Unaligned split origins combined with full K-tile reads cause interior overlap. Global endpoint masking alone is insufficient.',
        [test([3,5,64,16,4,4,0],1,False), test([5,7,96,16,4,4,0],2,True),
         test([2,9,37,16,20,8,4],3,True), test([7,3,33,8,1,-4,2],4,False)],
        [test([1,11,6144,256,16,4,0],101,True), test([11,5,777,64,5,2,-4],102,True),
         test([3,17,7,16,20,-4,4],103,True), test([2,8,128,32,4,4,8],104,False),
         test([5,9,65,16,3,0,4],105,False), test([1,3,3584,256,3,4,0],106,True)],
        'operator_partitioning','L3'),
    'amd050': case('amd050', 'Compute alpha * (A @ B) + beta * C for configurable matrix storage and output packing.',
        ['M','N','K','A physically transposed (0/1)','B physically transposed (0/1)','4*alpha','4*beta','allow packed output (0/1)'],
        'Logical x=A[M,K], y=B[K,N], z=C[M,N], out[M,N]. A/B storage is transposed when requested. C/out are row-major. All float64.',
        ('    acc.y *= alpha;\n',''), 'https://github.com/ROCm/hipBLASLt/pull/1626',
        'The packed FP64 epilogue scales only the first accumulator. Unpacked shapes and alpha=1 conceal it; beta must remain independently correct.',
        [test([3,6,9,0,0,8,0,1],1,True),test([7,8,5,1,0,4,8,1],2,False),
         test([2,5,7,0,1,-4,4,1],3,False),test([4,10,11,1,1,2,-4,1],4,True)],
        [test([5,14,3,0,1,0,4,1],101,True),test([1,2,31,1,0,-8,0,1],102,True),
         test([3,12,13,1,1,8,4,0],103,False),test([7,3,17,0,0,8,0,1],104,False),
         test([9,18,6,1,1,1,2,1],105,True),test([2,4,8,0,0,4,0,1],106,False)],
        'operator_epilogue','L2'),
    'amd051': case('amd051', 'Compute the routing-weighted sum of expert linear projections.',
        ['tokens (1..16)','experts','K','N','scheduling groups (1..8)'],
        'x[tokens,K], y[experts,K,N], z[tokens,experts] routing weights. out[t,n]=sum_e(z[t,e]*sum_k(x[t,k]*y[e,k,n])). Contiguous float64.',
        ('    const int remainder = total % groups;\n'
         '    return cluster * quotient + (cluster < remainder ? cluster : remainder) + local;',
         '    return cluster * quotient + local;'),
        'https://github.com/ROCm/aiter/pull/7567',
        'A remainder-blind XCD-style tile remapping duplicates expert/column tiles and omits others. Stage two atomically counts duplicate work.',
        [test([9,18,5,32,8],1,True),test([4,8,7,32,8],2,False),
         test([3,3,4,16,8],3,True),test([7,5,9,19,1],4,False)],
        [test([16,11,3,33,8],101,True),test([1,7,11,17,4],102,True),
         test([5,16,4,16,8],103,False),test([2,9,7,15,8],104,True),
         test([6,5,5,31,3],105,True),test([3,4,3,48,4],106,False)],
        'operator_scheduling','L3',scope='HIP arithmetic/routing adaptation; MI250 does not have the source eight-XCD topology'),
    'amd052': case('amd052', 'Compute a two-stage gated projection with a padded intermediate width.',
        ['tokens','K','hidden width H','padded width P >= H','output width N','gate layout (0=separate,1=interleaved)','producer weight-row tile (32,64,128)'],
        'x[tokens,K]; y[2*H,K] holds gate/up weights, as [gate rows,up rows] or interleaved pairs; z[P,N] is the down matrix with zero rows H:P. out=ReLU(x@gate.T)*(x@up.T) @ z[:H,:]. Float64. Padding must not depend on previous workspace contents.',
        ('const int physical_rows = 2 * plan.padded;', 'const int physical_rows = 2 * plan.hidden + (plan.padded - plan.hidden);'),
        'https://github.com/ROCm/aiter/pull/6598',
        'Launch arithmetic mixes weight rows with intermediate columns. Unwritten padded columns reach the consumer; zero weights do not suppress NaNs.',
        [test([1,3,576,640,5,1,64],1,True),test([4,5,64,64,7,0,64],2,False),
         test([2,7,31,64,3,1,32],3,True),test([3,4,63,64,9,0,128],4,False)],
        [test([7,3,65,160,11,0,64],101,True),test([1,5,96,160,2,1,32],102,True),
         test([5,6,33,64,5,0,32],103,False,poison=127),test([2,4,32,32,3,1,32],104,False),
         test([3,9,127,128,4,1,128],105,False),test([2,5,160,320,7,0,128],106,True)],
        'operator_pipeline','L3',scope='HIP producer/consumer coverage adaptation using FP64 and ReLU; not a native FP8/MX or full MoE reproduction'),
    'amd053': case('amd053', 'Compute rowwise weighted sums and return values rounded once to BF16.',
        ['rows','columns','split count','direction (0/1)','dilation >= 1'],
        'x[rows,columns], y[columns]; z unused. out[r]=BF16_RNE(sum_c(x[r,c]*y[c])), expanded to float64. Products and FP32 sums are exact in the supplied domain. Parameters select solver paths without changing this reduced operation.',
        ('const bool need_cast = solver.accumulation;', 'const bool need_cast = need_set_zero;'),
        'https://github.com/ROCm/MIOpen/pull/3440',
        'The invoker reuses an unconditional zeroing flag as the casting decision. Direct BF16 results are overwritten from an unused FP32 workspace.',
        [test([17,11,1,0,1],1,True),test([129,13,3,0,1],2,False),
         test([33,7,1,1,2],3,False),test([65,9,1,1,1],4,True)],
        [test([1,17,1,0,3],101,True),test([257,31,5,1,1],102,False),
         test([7,3,1,1,4],103,False),test([35,37,1,0,1],104,True),
         test([63,19,2,0,2],105,False),test([3,65,1,1,1],106,True)],
        'operator_dispatch','L2',scope='HIP invocation/type adaptation; reduced weighted reduction, not full MIOpen convolution'),
    'amd054': case('amd054', 'Compute exclusive prefix sums plus per-element base offsets using caller-owned scratch.',
        ['count'],
        'x[count] nonnegative int32 counts, y[count] int32 base offsets; z unused. out[i]=y[i]+sum(x[:i]); sums fit int32. Scratch can begin at any byte address. hipCUB/rocPRIM from the recorded environment is available.',
        ('    const uintptr_t address = reinterpret_cast<uintptr_t>(raw);\n'
         '    return {reinterpret_cast<void*>((address + 255) & ~uintptr_t(255)), required + 255};',
         '    return {raw, required};'),
        'https://github.com/ROCm/rocm-libraries/issues/8263',
        'The scan backend receives an unaligned caller suballocation. Repair must cover physical alignment and the size-query/execution agreement.',
        [test([262144],1,False,offset=0),test([1048576],2,True,offset=4),
         test([524288],3,True,offset=5),test([4097],4,False,offset=256)],
        [test([1048593],101,True,offset=12),test([524311],102,True,offset=6),
         test([262177],103,True,offset=260),test([8193],104,False,offset=8),
         test([1048576],105,True,offset=20),test([65537],106,False,offset=0)],
        'operator_workspace','L3',dtype='int32',intermittent=True,
        scope='hipCUB/rocPRIM runtime reproducer wrapped as a caller-owned workspace task; backend version is essential'),
}
