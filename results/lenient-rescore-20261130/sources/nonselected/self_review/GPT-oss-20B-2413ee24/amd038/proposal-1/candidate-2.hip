#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid   = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane  = threadIdx.x % 64;                // lane within the wave
    const int base  = blockIdx.x * 64;                 // start of this row
    const int width = aux[base];                       // subgroup width
    int value = x[tid];

    // Reduce within each subgroup of `width` lanes
    for (int offset = width / 2; offset; offset /= 2)
        value += __shfl_down(value, offset, width);

    // Broadcast the subgroup sum from the subgroup leader (lane 0 of the subgroup)
    int groupBase = lane - (lane % width);             // first lane of this subgroup
    out[tid] = __shfl(value, groupBase, width);
}
