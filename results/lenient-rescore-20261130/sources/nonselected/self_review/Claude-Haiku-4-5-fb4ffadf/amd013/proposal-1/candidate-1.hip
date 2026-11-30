#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int row_offset = row * 64;
    
    // aux[lane] gives the column index within the row
    int col = aux[row_offset + lane];
    
    // Read from x at the appropriate position and write to out
    out[tid] = x[row_offset + col];
}
