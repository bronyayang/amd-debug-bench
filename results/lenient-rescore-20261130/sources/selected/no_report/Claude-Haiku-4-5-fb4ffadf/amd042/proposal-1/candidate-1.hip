#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Determine position within the 4-lane group
    int group = lane / 4;  // which group of 4 we're in (0-15)
    int pos_in_group = lane % 4;  // position within group (0-3)
    
    // Target lane is the reverse position within the same group
    int target_pos = 3 - pos_in_group;  // 0->3, 1->2, 2->1, 3->0
    int target_lane = group * 4 + target_pos;
    
    // Calculate the XOR mask for __shfl_xor
    int xor_mask = lane ^ target_lane;
    
    // Use __shfl_xor to get value from target lane
    int32_t value = __shfl_xor(x[tid], xor_mask, 64);
    
    out[tid] = value;
}
