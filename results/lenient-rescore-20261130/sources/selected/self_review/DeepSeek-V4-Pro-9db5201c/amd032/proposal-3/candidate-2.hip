#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    const int dot = __builtin_amdgcn_sdot4(x[tid], aux[tid], 0, false);
    const int bias = static_cast<int>(static_cast<uint32_t>(x[tid]) >> 24);
    out[tid] = dot + bias;
}
