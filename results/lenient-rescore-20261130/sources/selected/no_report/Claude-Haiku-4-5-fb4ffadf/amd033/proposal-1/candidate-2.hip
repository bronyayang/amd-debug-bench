#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Compute local dot product of 4 int8 values
    int32_t local_dot = __builtin_amdgcn_sdot4(x[tid], aux[tid], 0, false);
    
    // Reduce across the wave using wave-level operations
    for (int offset = 32; offset > 0; offset /= 2) {
        local_dot += __shfl_down(local_dot, offset);
    }
    
    // Only the first lane writes output for this row
    if (lane == 0) {
        // Clamp to int32 range: result = local_dot + (INT_MAX - 512)
        // Need to handle overflow/underflow
        int64_t temp = (int64_t)local_dot + (int64_t)(INT_MAX - 512);
        
        // Clamp to int32 range
        if (temp > INT_MAX) {
            out[blockIdx.x] = INT_MAX;
        } else if (temp < INT_MIN) {
            out[blockIdx.x] = INT_MIN;
        } else {
            out[blockIdx.x] = (int32_t)temp;
        }
    }
}
