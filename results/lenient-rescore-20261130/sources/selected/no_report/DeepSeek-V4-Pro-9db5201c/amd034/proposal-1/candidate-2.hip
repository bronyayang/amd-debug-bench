#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid < n) {
        int32_t x_val = x[tid];
        int32_t a_val = aux[tid];
        // byte0 is LSB, byte1 is next
        unsigned char x0 = x_val & 0xFF;
        unsigned char x1 = (x_val >> 8) & 0xFF;
        unsigned char a0 = a_val & 0xFF;
        unsigned char a1 = (a_val >> 8) & 0xFF;
        // Pack: [x.byte0, x.byte1, aux.byte0, aux.byte1]
        out[tid] = x0 | (x1 << 8) | (a0 << 16) | (a1 << 24);
    }
}
