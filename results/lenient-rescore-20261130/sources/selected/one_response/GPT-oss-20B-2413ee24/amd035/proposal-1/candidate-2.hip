#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= n) return;          // Guard against out‑of‑bounds threads

    const int32_t ix = x[tid];
    const int32_t ax = aux[tid];

    // Pack x.byte0, x.byte1 into low 16 bits, aux.byte0, aux.byte1 into high 16 bits
    out[tid] = (ix & 0xFFFF) | ((ax & 0xFFFF) << 16);
}
