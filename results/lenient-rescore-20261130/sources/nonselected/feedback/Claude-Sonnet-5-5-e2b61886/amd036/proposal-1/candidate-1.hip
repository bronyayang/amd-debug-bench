#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= n) return;
    uint32_t v = static_cast<uint32_t>(x[tid]);
    uint32_t r = (v << 24) | ((v & 0x0000FF00u) << 8) |
                 ((v >> 8) & 0x0000FF00u) | (v >> 24);
    out[tid] = static_cast<int32_t>(r);
}
