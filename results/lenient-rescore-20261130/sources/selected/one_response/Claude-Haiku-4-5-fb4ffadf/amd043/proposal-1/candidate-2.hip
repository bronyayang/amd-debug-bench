#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    int32_t value = x[tid];
    
    // Reverse within each 4-lane group
    int target_lane = (lane & ~3) | (3 - (lane & 3));
    int32_t result = __shfl_sync(0xFFFFFFFFU, value, target_lane, 64);
    
    out[tid] = result;
}
