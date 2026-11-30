#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Determine which 4-element group this lane belongs to
    int group = lane / 4;
    int pos_in_group = lane % 4;
    
    // The reversed position within the group
    int reversed_pos = group * 4 + (3 - pos_in_group);
    
    // Shuffle to get value from reversed position
    int32_t val = __shfl_sync(0xFFFFFFFFFFFFFFFFUL, x[tid], reversed_pos);
    
    out[tid] = val;
}
