#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int row = blockIdx.x;
    const int row_start = row * 64;
    const int weight = aux[row_start + lane];
    int value = x[tid] * weight;
    for (int offset = 32; offset; offset /= 2)
        value += __shfl_down(value, offset, 64);
    out[tid] = __shfl(value, 0, 64);
}
