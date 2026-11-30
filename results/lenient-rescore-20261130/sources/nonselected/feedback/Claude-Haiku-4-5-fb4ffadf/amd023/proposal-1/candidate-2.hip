#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int row = blockIdx.x;
    
    // Get the per-row aux value (window offset)
    const int window = aux[row * 64];  // aux is per-lane but row-uniform
    
    // Compute the column index: aux[row] + (lane % 32)
    const int col = window + (lane % 32);
    
    // Load from x[row][col]
    const int32_t value = x[row * 64 + col];
    
    // Write to output
    out[tid] = value;
}
