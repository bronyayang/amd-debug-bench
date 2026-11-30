#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int base = row * 64;
    const int width = aux[base];
    int value = x[base + lane];

    int subgroup_base = (lane / width) * width;
    for (int offset = width / 2; offset > 0; offset >>= 1)
        value += __shfl_down(value, offset, width);

    value = __shfl(value, subgroup_base, width);
    out[base + lane] = value;
}
