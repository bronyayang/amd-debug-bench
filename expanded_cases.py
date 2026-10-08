"""Additional synthetic HIP faults; private definitions, never agent input.

Case counts, mechanism counts, and repeated kernel contexts are reported separately.
All intrinsics execute with full waves; this cohort avoids race-based witnesses.
"""


def make_cases():
    cases = {}

    def tests(entries):
        return [dict(groups=rows, pattern=pattern, seed=seed,
                     faulty_should_fail=fails, **extra)
                for seed, (rows, pattern, fails, extra) in enumerate(entries)]

    def suite(benign, triggers):
        # Different seeds/row counts are tests, never additional benchmark cases.
        b, t = benign, triggers
        return dict(
            visible=tests([(1,b[0],False,{}),(1,t[0],True,{}),
                           (2,t[-1],True,{}),(2,b[-1],False,{})]),
            heldout=tests([(3,t[0],True,{}),(5,t[-1],True,{}),
                           (4,t[len(t)//2],True,{}),(3,b[-1],False,{}),
                           (1,b[0],False,{})]))

    def add(number, family, mechanism, context, operation, body, mutation,
            data, benign, triggers, aux='aux contains the per-lane parameters described by the operation.',
            row_width=64, **parameters):
        header = '''#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * ROW_WIDTH;
'''.replace('ROW_WIDTH',str(row_width))
        cases[f'amd{number:03d}'] = dict(
            family=family, mechanism=mechanism, context=context,
            operation=operation, aux_contract=aux, source=header+body+'\n}\n',
            mutation=mutation, explanation=mechanism.replace('_',' '),
            data=data, row_width=row_width, parameters=parameters,
            **suite(benign,triggers))

    votes = '    const uint64_t votes = __ballot(x[tid] > 0);\n'
    add(7,'wave_collectives','popcount_operand_width','predicate_count',
        'Count positive inputs per 64-element row; repeat the count in every lane.',
        votes+'    out[tid] = __popcll(votes);',
        ('__popcll(votes)','__popc(static_cast<uint32_t>(votes))'),
        'count',['lower','none'],['upper','mixed','all'])
    add(8,'wave_collectives','first_set_bit_operand_width','first_match',
        'Return the first positive-input lane in each row, or -1 if none; repeat in every lane.',
        votes+'    out[tid] = __ffsll(static_cast<unsigned long long>(votes)) - 1;',
        ('__ffsll(static_cast<unsigned long long>(votes))','__ffs(static_cast<uint32_t>(votes))'),
        'first',['lower','none'],['upper','lane47','lane63'])
    add(9,'wave_collectives','last_set_bit_operand_width','last_match',
        'Return the last positive-input lane in each row, or -1 if none; repeat in every lane.',
        votes+'    out[tid] = votes ? 63 - __clzll(votes) : -1;',
        ('votes ? 63 - __clzll(votes) : -1',
         'static_cast<uint32_t>(votes) ? 31 - __clz(static_cast<uint32_t>(votes)) : -1'),
        'last',['lower','none'],['upper','mixed','all'])
    add(10,'wave_collectives','ballot_bit_index_alias','predicate_membership',
        'Output 1 at each lane whose input is positive, otherwise 0.',
        votes+'    out[tid] = (votes >> lane) & 1ull;',
        ('votes >> lane','votes >> (lane & 31)'),
        'membership',['all','none'],['lower','upper','lane32'])
    add(11,'wave_collectives','prefix_mask_lane_alias','compaction_rank',
        'For each lane output the number of positive inputs strictly before it in its row.',
        votes+'''    const uint64_t below = (1ull << lane) - 1;
    out[tid] = __popcll(votes & below);''',
        ('1ull << lane','1ull << (lane & 31)'),
        'prefix_count',['none'],['lower','upper','all'])
    add(12,'lane_indexing','mbcnt_missing_low_half_carry','compaction_rank',
        'For each lane output the number of positive inputs strictly before it in its row.',
        votes+'''    const uint32_t low_count = __builtin_amdgcn_mbcnt_lo(static_cast<uint32_t>(votes), 0);
    out[tid] = __builtin_amdgcn_mbcnt_hi(static_cast<uint32_t>(votes >> 32), low_count);''',
        ('votes >> 32), low_count','votes >> 32), 0'),
        'prefix_count',['upper','none'],['lower','all','lane0'])
    add(13,'lane_indexing','mbcnt_lane_id_missing_high_half','lane_addressed_copy',
        'Copy each input element to the corresponding output element.',
        '''    const uint32_t low = __builtin_amdgcn_mbcnt_lo(~0u, 0);
    const uint32_t id = __builtin_amdgcn_mbcnt_hi(~0u, low);
    out[tid] = x[base + id];''',
        ('__builtin_amdgcn_mbcnt_hi(~0u, low)','low'),
        'copy',['constant'],['identity','reverse','rotate'])

    add(14,'lane_permutation','shuffle_width_assumption','indexed_wave_gather',
        'Output x[row, aux[row,lane]] for every lane; aux entries are in [0,63].',
        '    out[tid] = __shfl(x[tid], aux[tid], 64);',
        ('aux[tid], 64','aux[tid], 32'),
        'gather',['constant','identity'],['reverse','rotate','upper'])
    add(15,'lane_permutation','shuffle_width_assumption','xor_pair_sum',
        'Output x[row,lane] + x[row,lane XOR aux[row,0]]. Each row has a uniform XOR mask in [0,63].',
        '    out[tid] = x[tid] + __shfl_xor(x[tid], aux[base], 64);',
        ('aux[base], 64','aux[base], 32'),
        'xor_sum',['mask1','mask7'],['mask32','mask33','mask63'])
    add(16,'wave_scans','scan_missing_wave64_stage','inclusive_sum_scan',
        'Output the inclusive prefix sum of each row; inputs are small nonnegative integers.',
        '''    int value = x[tid];
    for (int offset = 1; offset < 64; offset *= 2) {
        const int previous = __shfl_up(value, offset, 64);
        if (lane >= offset) value += previous;
    }
    out[tid] = value;''',
        ('offset < 64','offset < 32'),
        'scan',['upper','none'],['lower','all','lane0'])
    add(17,'lane_permutation','shuffle_width_assumption','previous_lane_difference',
        'For lane >= aux[row,0], output x[lane]-x[lane-aux[row,0]]; otherwise output 0. The row-uniform distance is 1..31.',
        '''    const int distance = aux[base];
    const int previous = __shfl_up(x[tid], distance, 64);
    out[tid] = lane >= distance ? x[tid] - previous : 0;''',
        ('distance, 64','distance, 32'),
        'difference_up',['constant'],['distance1','distance7','distance15'])
    add(18,'lane_permutation','shuffle_width_assumption','next_lane_difference',
        'For lane+aux[row,0] < 64, output x[lane+aux[row,0]]-x[lane]; otherwise output 0. The row-uniform distance is 1..31.',
        '''    const int distance = aux[base];
    const int next = __shfl_down(x[tid], distance, 64);
    out[tid] = lane + distance < 64 ? next - x[tid] : 0;''',
        ('distance, 64','distance, 32'),
        'difference_down',['constant'],['distance1','distance7','distance15'])
    add(19,'lane_permutation','lane_selector_truncation','register_gather',
        'Output x[row, aux[row,lane]] for every lane; aux entries are in [0,63].',
        '''    const int src = aux[tid];
    out[tid] = __builtin_amdgcn_ds_bpermute(src << 2, x[tid]);''',
        ('src << 2','(src & 31) << 2'),
        'gather',['zero','low'],['identity','upper','last'])
    add(20,'lane_permutation','gather_scatter_instruction_confusion','register_permutation',
        'Output x[row, aux[row,lane]]; each aux row is a permutation of 0..63.',
        '    out[tid] = __builtin_amdgcn_ds_bpermute(aux[tid] << 2, x[tid]);',
        ('__builtin_amdgcn_ds_bpermute','__builtin_amdgcn_ds_permute'),
        'gather',['identity','reverse'],['rotate','permute','rotate3'])

    resource = '''    const uint32_t range_bytes = 64 * sizeof(int32_t);
    auto resource = __builtin_amdgcn_make_buffer_rsrc(
        const_cast<int32_t*>(x + base), 0, range_bytes, 0x00020000);
'''
    load = '''    auto value = __builtin_amdgcn_raw_buffer_load_b32(resource, aux[tid] * 4, 0, 0);
    out[tid] = __builtin_bit_cast(int32_t, value);'''
    add(21,'buffer_addressing','raw_buffer_vector_offset_units','buffer_gather',
        'Output x[row, aux[row,lane]]; aux entries are multiples of 4 in [0,60].',
        resource+load, ('aux[tid] * 4','aux[tid]'),
        'gather',['zero'],['aligned','aligned_reverse','aligned_upper'])
    add(22,'buffer_addressing','descriptor_missing_row_base','batched_buffer_gather',
        'Output x[row, aux[row,lane]]; aux entries are in [0,63].',
        resource+load, ('x + base','x'),
        'gather',['same_rows'],['identity','reverse','upper'])
    # This fault is dormant for a single row; choose multirow triggering tests.
    for cfg in cases['amd022']['visible']+cases['amd022']['heldout']:
        if cfg['faulty_should_fail']: cfg['groups'] = max(2,cfg['groups'])
    add(23,'buffer_addressing','raw_buffer_scalar_offset_units','window_gather',
        'Output x[row, aux[row,0] + lane%32]. aux is row-uniform and in {0,8,16,32}.',
        resource+'''    const int window = aux[base];
    auto value = __builtin_amdgcn_raw_buffer_load_b32(resource, (lane % 32) * 4, window * 4, 0);
    out[tid] = __builtin_bit_cast(int32_t, value);''',
        ('window * 4','window'),
        'window',['window0'],['window8','window16','window32'])
    add(24,'buffer_addressing','descriptor_base_counted_twice','batched_buffer_gather',
        'Output x[row, aux[row,lane]]; aux entries are in [0,63].',
        resource+load, ('aux[tid] * 4','(base + aux[tid]) * 4'),
        'gather',['zero_values'],['identity','reverse','upper'])
    for cfg in cases['amd024']['visible']+cases['amd024']['heldout']:
        if cfg['faulty_should_fail']: cfg['groups'] = max(2,cfg['groups'])
    add(25,'buffer_descriptors','descriptor_range_units','masked_buffer_store',
        'Output x at lanes where aux is positive, and 0 at other lanes.',
        '''    out[tid] = 0;
    const uint32_t range_bytes = 64 * sizeof(int32_t);
    auto resource = __builtin_amdgcn_make_buffer_rsrc(out + base, 0, range_bytes, 0x00020000);
    if (aux[tid] > 0)
        __builtin_amdgcn_raw_buffer_store_b32(__builtin_bit_cast(uint32_t, x[tid]), resource, lane * 4, 0, 0);''',
        ('range_bytes = 64 * sizeof(int32_t)','range_bytes = 64'),
        'masked_store',['low','none'],['upper','all','lane47'])
    add(26,'buffer_payloads','raw_store_bitcast_vs_conversion','integer_buffer_copy',
        'Copy all int32 input elements to output without changing their bit patterns.',
        '''    auto resource = __builtin_amdgcn_make_buffer_rsrc(out + base, 0, 256, 0x00020000);
    __builtin_amdgcn_raw_buffer_store_b32(__builtin_bit_cast(uint32_t, x[tid]), resource, lane * 4, 0, 0);''',
        ('__builtin_bit_cast(uint32_t, x[tid])','__builtin_bit_cast(uint32_t, static_cast<float>(x[tid]))'),
        'copy',['zero_values'],['identity','reverse','negative'])
    add(27,'buffer_payloads','raw_load_conversion_vs_bitcast','integer_buffer_gather',
        'Output x[row, aux[row,lane]]; inputs contain small positive integers encoded as int32.',
        resource+load, ('__builtin_bit_cast(int32_t, value)','static_cast<int32_t>(__builtin_bit_cast(float, value))'),
        'gather',['zero_values'],['identity','reverse','upper'])

    reduce_sum = '''    for (int offset = 32; offset; offset /= 2)
        value += __shfl_down(value, offset, 64);
    out[tid] = __shfl(value, 0, 64);'''
    add(28,'lane_uniformity','readfirstlane_misuse','weighted_row_sum',
        'Sum x*aux per 64-element row and repeat the result in every lane. Inputs and weights are small integers.',
        '''    const int weight = aux[tid];
    int value = x[tid] * weight;
'''+reduce_sum,
        ('const int weight = aux[tid]','const int weight = __builtin_amdgcn_readfirstlane(aux[tid])'),
        'weighted_sum',['uniform','zero_values'],['varying','alternating','upper_weights'])
    add(29,'lane_uniformity','readfirstlane_misuse','per_lane_sign_transform',
        'Output x where aux is positive; output -x otherwise. aux may differ across lanes.',
        '''    const int flag = aux[tid];
    out[tid] = flag > 0 ? x[tid] : -x[tid];''',
        ('const int flag = aux[tid]','const int flag = __builtin_amdgcn_readfirstlane(aux[tid])'),
        'sign_transform',['uniform','none'],['alternating','upper','lane47'])
    add(30,'lane_uniformity','fixed_first_lane_vs_selected_lane','selected_lane_broadcast',
        'Repeat x[row,aux[row,0]] throughout each row. aux is row-uniform in [0,63].',
        '    out[tid] = __builtin_amdgcn_readlane(x[tid], aux[base]);',
        ('__builtin_amdgcn_readlane(x[tid], aux[base])','__builtin_amdgcn_readfirstlane(x[tid])'),
        'broadcast',['zero','constant'],['last','uniform','lane32'])

    add(31,'packed_arithmetic','packed_dot_signedness','int8_dot_product',
        'Treat each x and aux int32 as four packed signed int8 values. Output the sum of their four pairwise products.',
        '    out[tid] = __builtin_amdgcn_sdot4(x[tid], aux[tid], 0, false);',
        ('__builtin_amdgcn_sdot4','__builtin_amdgcn_udot4'),
        'dot',['positive','zeros'],['signed','negative','mixed_sign'])
    add(32,'packed_arithmetic','packed_dot_accumulator_dropped','biased_int8_dot',
        'Output signed-int8 dot(x,aux) plus the unsigned top byte of x.',
        '''    const int bias = static_cast<uint32_t>(x[tid]) >> 24;
    out[tid] = __builtin_amdgcn_sdot4(x[tid], aux[tid], bias, false);''',
        ('aux[tid], bias, false','aux[tid], 0, false'),
        'dot_bias',['top_zero','zeros'],['positive','signed','negative'])
    add(33,'packed_arithmetic','packed_dot_saturation_flag','saturating_int8_accumulate',
        'Compute signed-int8 dot(x,aux) plus INT_MAX-512, clamped to the int32 range.',
        '    out[tid] = __builtin_amdgcn_sdot4(x[tid], aux[tid], INT_MAX - 512, true);',
        ('INT_MAX - 512, true','INT_MAX - 512, false'),
        'dot_saturate',['small','zeros'],['large_positive','large_negative_pair','mixed_large'])
    add(34,'packed_layout','byte_perm_operand_order','packed_pair_interleave',
        'For each pair of int32 words, output bytes [x.byte0,x.byte1,aux.byte0,aux.byte1], where byte0 is least significant.',
        '    out[tid] = __builtin_amdgcn_perm(aux[tid], x[tid], 0x05040100);',
        ('__builtin_amdgcn_perm(aux[tid], x[tid]','__builtin_amdgcn_perm(x[tid], aux[tid]'),
        'interleave',['identical','zeros'],['distinct','positive','signed'])
    add(35,'packed_layout','byte_perm_selector_half','packed_pair_interleave',
        'For each pair of int32 words, output bytes [x.byte0,x.byte1,aux.byte0,aux.byte1], where byte0 is least significant.',
        '    out[tid] = __builtin_amdgcn_perm(aux[tid], x[tid], 0x05040100);',
        ('0x05040100','0x07060302'),
        'interleave',['repeat16','zeros'],['distinct','positive','signed'])
    add(36,'packed_layout','byte_perm_selector_order','packed_byte_reverse',
        'Reverse the four bytes of each int32 input word. aux is unused.',
        '    out[tid] = __builtin_amdgcn_perm(0, x[tid], 0x00010203);',
        ('0x00010203','0x03020100'),
        'byte_reverse',['palindrome','zeros'],['distinct','positive','signed'])

    add(37,'wave_scans','subgroup_scan_guard_uses_wave_lane','segmented_prefix_sum',
        'Compute independent inclusive sums in adjacent subgroups of width aux[row,0] in {8,16,32,64}.',
        '''    const int width = aux[base];
    const int local_lane = lane % width;
    int value = x[tid];
    for (int offset = 1; offset < width; offset *= 2) {
        const int previous = __shfl_up(value, offset, 64);
        if (local_lane >= offset) value += previous;
    }
    out[tid] = value;''',
        ('local_lane >= offset','lane >= offset'),
        'subgroup_scan',['width64','zero_values'],['width8','width16','width32'])
    add(38,'wave_collectives','subgroup_broadcast_uses_wave_width','segmented_row_sum',
        'Sum each contiguous subgroup of width aux[row,0] in {8,16,32,64}; repeat its sum within that subgroup.',
        '''    const int width = aux[base];
    int value = x[tid];
    for (int offset = width / 2; offset; offset /= 2)
        value += __shfl_down(value, offset, width);
    out[tid] = __shfl(value, 0, width);''',
        ('__shfl(value, 0, width)','__shfl(value, 0, 64)'),
        'subgroup_sum',['width64','zero_values'],['width8','width16','width32'])
    add(39,'wave_partitioning','wave_index_uses_warp32_divisor','two_wave_gather',
        'Each 128-element row consists of two independent 64-element waves. Gather within the current wave using aux indices in [0,63].',
        '''    const int wave_id = threadIdx.x / 64;
    out[tid] = x[base + (wave_id % 2) * 64 + aux[tid]];''',
        ('threadIdx.x / 64;\n    out','threadIdx.x / 32;\n    out'),
        'two_wave_gather',['halves_equal','constant'],['identity','reverse','rotate'],row_width=128)
    add(40,'wave_partitioning','gather_omits_wave_base','two_wave_gather',
        'Each 128-element row consists of two independent 64-element waves. Gather within the current wave using aux indices in [0,63].',
        '    out[tid] = x[base + wave * 64 + aux[tid]];',
        ('base + wave * 64 + aux[tid]','base + aux[tid]'),
        'two_wave_gather',['halves_equal','constant'],['identity','reverse','rotate'],row_width=128)
    add(41,'dpp_lane_operations','dpp_row_shift_direction','row_neighbor_difference',
        'Within each 16-lane row, output x[lane]-x[lane-1] for local lanes 1..14; output 0 at lanes 0 and 15.',
        '''    const int previous = __builtin_amdgcn_mov_dpp(x[tid], 0x111, 0xf, 0xf, false);
    const int local = lane % 16;
    out[tid] = local > 0 && local < 15 ? x[tid] - previous : 0;''',
        ('0x111','0x101'), 'dpp_difference',['constant'],['identity','reverse','negative'])
    add(42,'dpp_lane_operations','dpp_quad_selector_order','quad_reverse',
        'Reverse the four values in every contiguous four-lane group.',
        '    out[tid] = __builtin_amdgcn_mov_dpp(x[tid], 0x1b, 0xf, 0xf, false);',
        ('0x1b','0xe4'), 'quad_reverse',['constant'],['identity','reverse','negative'])
    add(43,'dpp_lane_operations','dpp_row_enable_mask','quad_reverse',
        'Reverse the four values in every contiguous four-lane group.',
        '    out[tid] = __builtin_amdgcn_update_dpp(x[tid], x[tid], 0x1b, 0xf, 0xf, false);',
        ('0x1b, 0xf, 0xf','0x1b, 0x3, 0xf'), 'quad_reverse',['constant'],['identity','reverse','negative'])
    add(44,'dpp_lane_operations','dpp_bank_enable_mask','quad_reverse',
        'Reverse the four values in every contiguous four-lane group.',
        '    out[tid] = __builtin_amdgcn_update_dpp(x[tid], x[tid], 0x1b, 0xf, 0xf, false);',
        ('0x1b, 0xf, 0xf','0x1b, 0xf, 0x5'), 'quad_reverse',['constant'],['identity','reverse','negative'])
    add(45,'dpp_lane_operations','dpp_row_vs_halfrow_mirror','row_reverse',
        'Reverse the sixteen values in every contiguous sixteen-lane group.',
        '    out[tid] = __builtin_amdgcn_mov_dpp(x[tid], 0x140, 0xf, 0xf, false);',
        ('0x140','0x141'), 'row_reverse',['constant'],['identity','reverse','negative'])
    add(46,'wave_collectives','all_vote_mask_uses_warp32_constant','wave_consensus',
        'Output 1 in every lane if all 64 inputs in its row are positive; otherwise output 0.',
        votes+'    out[tid] = votes == ~0ull;',
        ('votes == ~0ull','votes == 0xffffffffull'),
        'all_vote',['none','upper'],['all','lower'])
    add(47,'wave_collectives','incomplete_reduction','row_maximum',
        'Output the maximum input in each 64-element row, repeated in all its lanes.',
        '''    int value = x[tid];
    for (int offset = 32; offset; offset /= 2) {
        const int other = __shfl_down(value, offset, 64);
        value = value > other ? value : other;
    }
    out[tid] = __shfl(value, 0, 64);''',
        ('int offset = 32','int offset = 16'),
        'row_max',['lower','none'],['upper','lane47','lane63'])
    add(48,'buffer_addressing','vector_buffer_stride_units','vector_pair_copy',
        'Copy every input int32 to its corresponding output position without changing its bits.',
        resource+'''    using int2 = int32_t __attribute__((ext_vector_type(2)));
    auto raw = __builtin_amdgcn_raw_buffer_load_b64(resource, (lane / 2) * 8, 0, 0);
    const int2 pair = __builtin_bit_cast(int2, raw);
    out[tid] = pair[lane % 2];''',
        ('(lane / 2) * 8','(lane / 2) * 4'),
        'copy',['constant','zero_values'],['identity','reverse','negative'])
    return cases
