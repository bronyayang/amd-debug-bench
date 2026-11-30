#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Determine position within 4-lane group
    int group = lane / 4;  // which group of 4
    int pos_in_group = lane % 4;  // position within group
    
    // Reversed position within the group
    int reversed_pos = 3 - pos_in_group;
    
    // Target lane is in the same group but at reversed position
    int target_lane = group * 4 + reversed_pos;
    
    // Calculate source index for reversed position
    int source_tid = (tid / 64) * 64 + target_lane;
    
    out[tid] = x[source_tid];
}
