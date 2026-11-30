#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x % 64;
    
    // aux[row, 0] is the per-row parameter (row-uniform)
    const int window = aux[row * 64];
    
    // Compute the column index: window + (lane % 32)
    const int col = window + (lane % 32);
    
    // Load from x[row, col]
    const int32_t value = x[row * 64 + col];
    
    // Write to output
    out[row * 64 + lane] = value;
}
