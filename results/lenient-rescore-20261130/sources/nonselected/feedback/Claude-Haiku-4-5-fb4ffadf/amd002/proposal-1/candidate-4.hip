#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int row_offset = row * 64;
    
    // For this row and lane, read aux to get source index
    const int src_idx = aux[row_offset + lane];
    
    // Read from x at that index (same row, source index)
    const int32_t value = x[row_offset + src_idx];
    
    // Write to output
    out[row_offset + lane] = value;
}
