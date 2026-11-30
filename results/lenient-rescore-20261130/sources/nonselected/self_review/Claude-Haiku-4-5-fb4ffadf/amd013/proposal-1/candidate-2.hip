#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int row_offset = row * 64;
    
    // aux contains per-lane parameters; use it to determine source column
    int src_col = aux[row_offset + lane];
    
    // Copy from x to out using the specified column index
    out[tid] = x[row_offset + src_col];
}
