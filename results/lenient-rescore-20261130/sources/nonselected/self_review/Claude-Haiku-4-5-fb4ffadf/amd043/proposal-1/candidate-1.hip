#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * 64 + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Determine position within 4-lane group
    int pos_in_group = lane % 4;
    int group_base = lane - pos_in_group;
    
    // Target position after reversal (3-pos within group)
    int target_pos = 3 - pos_in_group;
    int target_lane = group_base + target_pos;
    
    // Use DPP to reverse within 4-lane groups
    // DPP control 0x1b performs [3,2,1,0] permutation in each 4-lane group
    int32_t value = __builtin_amdgcn_update_dpp(x[tid], x[tid], 0x1b, 0x0, 0xf, false);
    
    out[tid] = value;
}
