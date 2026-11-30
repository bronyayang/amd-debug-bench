#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Extract bytes 0 and 1 from x and aux
    uint32_t x_val = (uint32_t)x[tid];
    uint32_t aux_val = (uint32_t)aux[tid];
    
    uint32_t x0 = (x_val >> 0) & 0xFF;
    uint32_t x1 = (x_val >> 8) & 0xFF;
    uint32_t aux0 = (aux_val >> 0) & 0xFF;
    uint32_t aux1 = (aux_val >> 8) & 0xFF;
    
    // Pack as [x0, x1, aux0, aux1]
    uint32_t result = (aux1 << 24) | (aux0 << 16) | (x1 << 8) | x0;
    out[tid] = (int32_t)result;
}
