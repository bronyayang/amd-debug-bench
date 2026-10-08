#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    const int width = aux[base];
    int value = x[tid];
    for (int offset = width / 2; offset; offset /= 2)
        value += __shfl_down(value, offset, width);
    out[tid] = __shfl(value, 0, width);
}
