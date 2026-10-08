#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    const int previous = __builtin_amdgcn_mov_dpp(x[tid], 0x111, 0xf, 0xf, false);
    const int local = lane % 16;
    out[tid] = local > 0 && local < 15 ? x[tid] - previous : 0;
}
