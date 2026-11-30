#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid < n) {
        int32_t x_val = x[tid];
        int32_t a_val = aux[tid];
        // Extract bytes: LSB = byte0
        unsigned char x0 = x_val & 0xFF;
        unsigned char x1 = (x_val >> 8) & 0xFF;
        unsigned char a0 = a_val & 0xFF;
        unsigned char a1 = (a_val >> 8) & 0xFF;
        // Combine: [a1, a0, x1, x0] in little-endian order
        int32_t result = x0 | (x1 << 8) | (a0 << 16) | (a1 << 24);
        out[tid] = result;
    }
}
