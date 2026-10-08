#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int base = blockIdx.x * 64;
    const int row_base = __builtin_amdgcn_readfirstlane(base);
    const int src = __builtin_amdgcn_readfirstlane(aux[tid]);
    out[tid] = x[row_base + src];
}
