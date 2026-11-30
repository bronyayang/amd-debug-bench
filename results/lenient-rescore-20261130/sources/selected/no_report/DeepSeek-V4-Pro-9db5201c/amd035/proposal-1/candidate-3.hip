#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int tid = row * 64 + lane;
    if (tid >= n) return;
    out[tid] = __builtin_amdgcn_perm(x[tid], aux[tid], 0x05040100);
}
