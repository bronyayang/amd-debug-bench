#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;  // lane is 0-63
    
    // Output index
    const int out_idx = row * 64 + lane;
    
    // Auxiliary index to look up the column
    const int aux_idx = row * 64 + lane;
    int col = aux[aux_idx];
    
    // Input index: x[row, col]
    const int x_idx = row * 64 + col;
    
    out[out_idx] = x[x_idx];
}
