#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int row_base = row * 64;
    
    // Get the lane index from aux for this row and lane
    int32_t aux_idx = aux[row_base + lane];
    
    // Read from x[row, aux_idx] and write to out[row, lane]
    out[row_base + lane] = x[row_base + aux_idx];
}
