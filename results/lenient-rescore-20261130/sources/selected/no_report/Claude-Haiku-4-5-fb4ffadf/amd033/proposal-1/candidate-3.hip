#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int lane = threadIdx.x % 64;
    const int row = blockIdx.x;
    
    // Compute local dot product of 4 int8 values packed in x[tid] and aux[tid]
    const int tid = row * 64 + lane;
    int32_t local_dot = __builtin_amdgcn_sdot4(x[tid], aux[tid], 0, false);
    
    // Reduce across the wave
    for (int offset = 32; offset > 0; offset /= 2) {
        local_dot += __shfl_down(local_dot, offset);
    }
    
    // Only lane 0 writes the output for this row
    if (lane == 0) {
        int64_t temp = (int64_t)local_dot + (int64_t)(INT_MAX - 512);
        
        if (temp > INT_MAX) {
            out[row] = INT_MAX;
        } else if (temp < INT_MIN) {
            out[row] = INT_MIN;
        } else {
            out[row] = (int32_t)temp;
        }
    }
}
