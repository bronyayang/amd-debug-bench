#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int base = blockIdx.x * 64;
    const int width = aux[base];
    
    int value = x[tid];
    
    // Compute which subgroup this lane belongs to
    const int subgroup_idx = lane / width;
    const int local_lane = lane % width;
    
    // Perform inclusive scan within the subgroup
    for (int offset = 1; offset < width; offset *= 2) {
        int previous = __shfl_up(value, offset, 64);
        // Only accumulate if we're not at a subgroup boundary
        if (local_lane >= offset) {
            value += previous;
        }
    }
    
    out[tid] = value;
}
