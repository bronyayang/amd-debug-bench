#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int idx = row * 64 + lane;
    const int distance = aux[row * 64];
    const int previous = __shfl_up(x[idx], distance);
    out[idx] = (lane >= distance) ? x[idx] - previous : 0;
}
