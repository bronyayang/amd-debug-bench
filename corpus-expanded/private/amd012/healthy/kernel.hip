#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    const uint64_t votes = __ballot(x[tid] > 0);
    const uint32_t low_count = __builtin_amdgcn_mbcnt_lo(static_cast<uint32_t>(votes), 0);
    out[tid] = __builtin_amdgcn_mbcnt_hi(static_cast<uint32_t>(votes >> 32), low_count);
}
