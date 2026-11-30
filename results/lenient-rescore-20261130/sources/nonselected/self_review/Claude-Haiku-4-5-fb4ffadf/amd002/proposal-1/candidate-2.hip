#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int idx = row * 64 + lane;
    
    // Read the index from aux
    const int src_idx = aux[idx];
    
    // Calculate the absolute position: same row, indexed by aux value
    const int src_pos = row * 64 + src_idx;
    
    // Write the value from x at the source position
    out[idx] = x[src_pos];
}
