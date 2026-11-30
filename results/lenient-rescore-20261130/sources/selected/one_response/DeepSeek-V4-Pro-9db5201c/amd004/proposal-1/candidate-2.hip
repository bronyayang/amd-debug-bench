#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    int value = x[tid];

    // 64-lane reduction: start at 32 to cover the full wave.
    for (int offset = 32; offset > 0; offset /= 2) {
        value += __shfl_down(value, offset, 64);
    }

    // Broadcast the sum from lane 0 to all lanes in the wave.
    out[tid] = __shfl(value, 0, 64);
}
