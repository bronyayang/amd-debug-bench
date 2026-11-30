#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    // const int base = blockIdx.x * 64; // not used
    int value = x[tid];
    // Reduce across all 64 lanes: start with offset 32.
    for (int offset = 32; offset > 0; offset /= 2)
        value += __shfl_down(value, offset, 64);
    // Broadcast lane 0's result to all lanes.
    out[tid] = __shfl(value, 0, 64);
}
