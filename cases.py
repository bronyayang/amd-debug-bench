"""Private case definitions and mutation ground truth; never export to an agent."""

HEADER = '''#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int base = blockIdx.x * 64;
'''


def source(body):
    return HEADER + body + '\n}\n'


def test(groups, pattern, seed, fails, width=None):
    result = dict(groups=groups, pattern=pattern, seed=seed, faulty_should_fail=fails)
    if width is not None:
        result['width'] = width
    return result


COUNT_TESTS = {
    'visible': [test(1, 'lower', 0, False), test(1, 'upper', 1, True),
                test(2, 'mixed', 2, True), test(2, 'none', 3, False)],
    'heldout': [test(3, 'all', 11, True), test(5, 'lane63', 12, True),
                test(4, 'lane32', 13, True), test(2, 'lane0', 14, False),
                test(1, 'none', 15, False)],
}

CASES = {
    'amd001': dict(
        family='wave_collectives', mechanism='ballot_width',
        operation='Count positive elements in each 64-element row and repeat that count in every output lane.',
        aux_contract='aux is unused and contains zeros.',
        source=source('''    uint64_t votes = __ballot(x[tid] > 0);
    out[tid] = __popcll(votes);'''),
        mutation=('uint64_t votes', 'uint32_t votes'),
        explanation='Narrowing the 64-lane ballot discards votes from lanes 32 through 63.',
        **COUNT_TESTS,
    ),
    'amd002': dict(
        family='lane_permutation', mechanism='byte_addressed_shuffle',
        operation='For every row and lane, write x[row, aux[row, lane]] to out[row, lane].',
        aux_contract='Each aux entry is an integer lane index in [0, 63].',
        source=source('''    const int src = aux[tid];
    out[tid] = __builtin_amdgcn_ds_bpermute(src << 2, x[tid]);'''),
        mutation=('src << 2', 'src'),
        explanation='ds_bpermute consumes a byte address; removing the scale reads the wrong lane.',
        visible=[test(1, 'zero', 0, False), test(1, 'identity', 1, True),
                 test(2, 'reverse', 2, True), test(2, 'permute', 3, True)],
        heldout=[test(3, 'rotate', 11, True), test(5, 'upper', 12, True),
                 test(1, 'last', 13, True), test(4, 'zero', 14, False),
                 test(2, 'identity', 15, True)],
    ),
    'amd003': dict(
        family='lane_uniformity', mechanism='readfirstlane_misuse',
        operation='For every row and lane, write x[row, aux[row, lane]] to out[row, lane].',
        aux_contract='Each aux entry is an integer lane index in [0, 63]; indices may differ between lanes.',
        source=source('''    const int row_base = __builtin_amdgcn_readfirstlane(base);
    const int src = aux[tid];
    out[tid] = x[row_base + src];'''),
        mutation=('const int src = aux[tid];', 'const int src = __builtin_amdgcn_readfirstlane(aux[tid]);'),
        explanation='Applying readfirstlane to a varying index broadcasts one lane\'s index to the wave.',
        visible=[test(1, 'uniform', 0, False), test(1, 'identity', 1, True),
                 test(2, 'reverse', 2, True), test(2, 'permute', 3, True)],
        heldout=[test(3, 'uniform', 11, False), test(5, 'rotate', 12, True),
                 test(4, 'upper', 13, True), test(2, 'last', 14, False),
                 test(1, 'permute', 15, True)],
    ),
    'amd004': dict(
        family='wave_collectives', mechanism='incomplete_reduction',
        operation='Sum each 64-element input row and repeat the sum in every output lane. Inputs are small nonnegative integers.',
        aux_contract='aux is unused and contains zeros.',
        source=source('''    int value = x[tid];
    for (int offset = 32; offset > 0; offset /= 2)
        value += __shfl_down(value, offset, 64);
    out[tid] = __shfl(value, 0, 64);'''),
        mutation=('int offset = 32', 'int offset = 16'),
        explanation='Starting the reduction at offset 16 omits the contribution of the upper 32 lanes to lane zero.',
        **COUNT_TESTS,
    ),
    'amd005': dict(
        family='wave_collectives', mechanism='subgroup_ballot_alignment',
        operation='Count positive x values independently in contiguous subgroups of width aux[0], repeating each count within its subgroup.',
        aux_contract='All aux entries equal a width in {4, 8, 16, 32, 64}; each row has 64 elements.',
        source=source('''    const int width = aux[0];
    const int group_base = (lane / width) * width;
    const uint64_t votes = __ballot(x[tid] > 0);
    const uint64_t mask = width == 64 ? ~0ull : ((1ull << width) - 1);
    const uint64_t selected = (votes >> group_base) & mask;
    out[tid] = __popcll(selected);'''),
        mutation=('(votes >> group_base) & mask', 'votes & mask'),
        explanation='The wave-wide ballot must be shifted to the current subgroup before masking.',
        visible=[test(1, 'staggered', 0, False, 64), test(1, 'staggered', 1, True, 32),
                 test(2, 'staggered', 2, True, 16), test(2, 'balanced', 3, False, 8)],
        heldout=[test(3, 'staggered', 11, True, 4), test(5, 'staggered', 12, True, 8),
                 test(4, 'staggered', 13, True, 16), test(2, 'staggered', 14, True, 32),
                 test(1, 'staggered', 15, False, 64)],
    ),
    'amd006': dict(
        family='buffer_descriptors', mechanism='descriptor_range_units',
        operation='For every row and lane, write x[row, aux[row, lane]] to out[row, lane].',
        aux_contract='Each aux entry is an integer lane index in [0, 63].',
        source=source('''    const uint32_t range_bytes = 64 * sizeof(int32_t);
    auto resource = __builtin_amdgcn_make_buffer_rsrc(
        const_cast<int32_t*>(x + base), 0, range_bytes, 0x00020000);
    auto value = __builtin_amdgcn_raw_buffer_load_b32(resource, aux[tid] * 4, 0, 0);
    out[tid] = __builtin_bit_cast(int32_t, value);'''),
        mutation=('range_bytes = 64 * sizeof(int32_t)', 'range_bytes = 64'),
        explanation='A raw buffer range measured in elements is four times too short for int32; valid logical reads are suppressed by the descriptor.',
        visible=[test(1, 'low', 0, False), test(1, 'identity', 1, True),
                 test(2, 'upper', 2, True), test(2, 'zero', 3, False)],
        heldout=[test(3, 'reverse', 11, True), test(5, 'permute', 12, True),
                 test(4, 'last', 13, True), test(2, 'low', 14, False),
                 test(1, 'upper', 15, True)],
    ),
}

from expanded_cases import make_cases
CASES.update(make_cases())

_LEGACY_CONTEXTS = {
    'amd001':'predicate_count', 'amd002':'register_gather',
    'amd003':'indexed_global_gather', 'amd004':'row_sum',
    'amd005':'subgroup_predicate_count', 'amd006':'buffer_gather',
}
for _cid, _spec in CASES.items():
    _spec.setdefault('context', _LEGACY_CONTEXTS.get(_cid, 'unspecified'))
    _spec.setdefault('row_width', 64)
    if 'data' in _spec:
        for _test in _spec['heldout']:
            _test['seed'] += 100

from operator_cases import OPERATOR_CASES
CASES.update(OPERATOR_CASES)

from queue_cases import QUEUE_CASES
CASES.update(QUEUE_CASES)

from native_cases import NATIVE_CASES
CASES.update(NATIVE_CASES)
