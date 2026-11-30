#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int row = blockIdx.x;
    const int aux_idx = row * 64 + lane;
    const int width = aux[aux_idx];
    
    int value = x[tid];
    
    // Sum within subgroup of size width
    for (int offset = width / 2; offset > 0; offset /= 2)
        value += __shfl_down(value, offset, width);
    
    // Broadcast sum to all lanes in the subgroup
    int subgroup_start = (lane / width) * width;
    out[tid] = __shfl(value, subgroup_start, width);
}
