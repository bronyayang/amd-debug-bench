#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int width = aux[tid];
    const int local_lane = lane % width;
    
    int value = x[tid];
    
    // Inclusive scan within subgroups of size width
    for (int offset = 1; offset < width; offset *= 2) {
        int previous = __shfl_up(value, offset, width);
        if (local_lane >= offset) {
            value += previous;
        }
    }
    
    out[tid] = value;
}
