#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int row_offset = row * 64;
    
    // Read the column index for this lane
    const int col_idx = aux[row_offset + lane];
    
    // Read and write the value from x[row, col_idx]
    out[row_offset + lane] = x[row_offset + col_idx];
}
