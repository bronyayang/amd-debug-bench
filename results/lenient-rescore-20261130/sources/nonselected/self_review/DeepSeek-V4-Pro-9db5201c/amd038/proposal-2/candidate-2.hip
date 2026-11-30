#include <hip/hip_runtime.h>
#include <stdint.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int idx = row * 64 + lane;
    const int width = aux[row * 64];

    int value = x[idx];
    int base_lane = (lane / width) * width;

    for (int offset = width >> 1; offset > 0; offset >>= 1)
        value += __shfl_down(value, offset, width);

    value = __shfl(value, base_lane, width);
    out[idx] = value;
}
