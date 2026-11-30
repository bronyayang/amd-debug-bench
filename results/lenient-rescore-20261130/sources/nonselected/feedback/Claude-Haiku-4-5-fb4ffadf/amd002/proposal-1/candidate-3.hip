#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int x_base = row * 64;
    const int aux_base = row * 64;
    
    // Each lane reads which source index it needs
    const int src_lane = aux[aux_base + lane];
    
    // Read the value from x at the source lane's position
    const int32_t x_value = x[x_base + src_lane];
    
    // Write to output
    const int out_base = row * 64;
    out[out_base + lane] = x_value;
}
