#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int row = blockIdx.x;
    const int xor_mask = aux[row * 64];
    out[tid] = x[tid] + __shfl_xor(x[tid], xor_mask, 32);
}
