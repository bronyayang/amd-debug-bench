#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid  = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int base = blockIdx.x * 64;
    const int width = aux[base];              // width of each subgroup
    const int local_lane = lane % width;      // lane index inside subgroup
    int value = x[tid];

    // Independent inclusive sum within each subgroup
    for (int offset = 1; offset < width; offset <<= 1) {
        const int previous = __shfl_up(value, offset, 64);
        if (local_lane >= offset) value += previous;
    }
    out[tid] = value;
}
