#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    int value = x[tid];
    for (int offset = 1; offset < 32; offset *= 2) {
        const int previous = __shfl_up(value, offset, 64);
        if (lane >= offset) value += previous;
    }
    out[tid] = value;
}
