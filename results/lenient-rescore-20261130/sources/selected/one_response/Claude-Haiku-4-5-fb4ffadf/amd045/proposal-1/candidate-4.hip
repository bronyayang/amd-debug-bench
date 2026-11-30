#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Determine which 16-lane group this lane belongs to
    const int group = lane / 16;
    const int pos_in_group = lane % 16;
    const int reversed_pos = 15 - pos_in_group;
    const int source_lane = group * 16 + reversed_pos;
    
    // Read value from source lane using shuffle
    int32_t result = __shfl_sync(0xFFFFFFFFFFFFFFFFUL, x[tid], source_lane);
    
    out[tid] = result;
}
