#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int lane = threadIdx.x % 64;
    const int row = blockIdx.x;
    const int row_offset = row * 64;
    
    // Read the index for this lane from aux
    const int col_idx = aux[row_offset + lane];
    
    // Read the value from x at [row, col_idx]
    const int value = x[row_offset + col_idx];
    
    // Use ds_bpermute to gather the value from lane col_idx
    // ds_bpermute reads from lane (col_idx & 31) in first 32 lanes
    // For full 64-lane support, we need to handle both halves
    const int src_offset = col_idx << 2;  // Convert lane index to byte offset
    const int result = __builtin_amdgcn_ds_bpermute(src_offset, value);
    
    out[row_offset + lane] = result;
}
