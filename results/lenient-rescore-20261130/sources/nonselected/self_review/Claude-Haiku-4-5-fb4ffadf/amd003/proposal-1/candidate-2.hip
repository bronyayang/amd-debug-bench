#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    
    // Each lane reads its own aux value for this row
    const int aux_idx = aux[row * 64 + lane];
    
    // Read from x[row][aux_idx]
    out[row * 64 + lane] = x[row * 64 + aux_idx];
}
