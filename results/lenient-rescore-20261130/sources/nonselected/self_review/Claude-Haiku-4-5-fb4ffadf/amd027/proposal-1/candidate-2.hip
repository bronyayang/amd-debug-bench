#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    
    // aux[tid] gives the column index to fetch from row
    const int col_idx = aux[tid];
    
    // Fetch x[row, col_idx]
    const int x_idx = row * 64 + col_idx;
    out[tid] = x[x_idx];
}
