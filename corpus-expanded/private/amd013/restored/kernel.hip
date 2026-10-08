#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    const uint32_t low = __builtin_amdgcn_mbcnt_lo(~0u, 0);
    const uint32_t id = __builtin_amdgcn_mbcnt_hi(~0u, low);
    out[tid] = x[base + id];
}
