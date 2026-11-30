#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Determine which 16-lane group this lane belongs to
    int group = lane / 16;
    int pos_in_group = lane % 16;
    
    // Calculate the reversed position within the group
    int reversed_pos = 15 - pos_in_group;
    int source_lane = group * 16 + reversed_pos;
    
    // Calculate the source thread ID (same row, different lane)
    int source_tid = (tid / 64) * 64 + source_lane;
    
    out[tid] = x[source_tid];
}
