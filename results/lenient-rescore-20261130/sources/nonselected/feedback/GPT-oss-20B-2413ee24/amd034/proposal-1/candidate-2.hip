#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= n) return;          // safety guard

    // Extract bytes
    const uint32_t x_val   = static_cast<uint32_t>(x[tid]);
    const uint32_t aux_val = static_cast<uint32_t>(aux[tid]);

    const uint32_t x_b0 = x_val & 0xFFu;
    const uint32_t x_b1 = (x_val >> 8) & 0xFFu;
    const uint32_t a_b0 = aux_val & 0xFFu;
    const uint32_t a_b1 = (aux_val >> 8) & 0xFFu;

    out[tid] = static_cast<int32_t>(
        (a_b1 << 24) | (a_b0 << 16) | (x_b1 << 8) | x_b0
    );
}
