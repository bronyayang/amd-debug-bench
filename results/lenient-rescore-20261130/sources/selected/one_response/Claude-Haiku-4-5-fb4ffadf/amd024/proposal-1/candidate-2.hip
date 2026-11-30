#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    
    // Global index: row * 64 + lane
    const int global_idx = row * 64 + lane;
    
    // Load the auxiliary index for this lane
    const int aux_idx = aux[global_idx];
    
    // Load from x[row * 64 + aux_idx]
    const int load_idx = row * 64 + aux_idx;
    
    // Write to output
    out[global_idx] = x[load_idx];
}
