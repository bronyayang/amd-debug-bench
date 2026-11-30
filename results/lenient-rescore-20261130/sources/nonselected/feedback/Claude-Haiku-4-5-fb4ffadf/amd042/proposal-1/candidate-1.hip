#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Which group of 4 does this lane belong to?
    const int group = lane / 4;
    // Position within the group (0-3)
    const int pos = lane % 4;
    // Reversed position within group
    const int reversed_pos = 3 - pos;
    // Target lane to read from
    const int target_lane = group * 4 + reversed_pos;
    
    // Use __shfl to get value from target lane
    int32_t value = x[tid];
    int32_t result = __shfl(value, target_lane, 64);
    
    out[tid] = result;
}
