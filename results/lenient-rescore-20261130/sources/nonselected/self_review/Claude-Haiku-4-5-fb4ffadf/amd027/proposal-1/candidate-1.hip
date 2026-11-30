#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int tid = row * 64 + lane;
    
    // Get the index from aux for this thread
    const int col_idx = aux[tid];
    
    // Load from x[row, col_idx]
    const int x_idx = row * 64 + col_idx;
    out[tid] = x[x_idx];
}
