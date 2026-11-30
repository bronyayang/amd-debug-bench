#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Determine which 16-element group this lane belongs to
    const int group = lane / 16;
    const int pos_in_group = lane % 16;
    
    // Calculate the source lane for reversing within the group
    // We want to reverse: position 0->15, 1->14, ..., 15->0 within each group
    const int src_lane = group * 16 + (15 - pos_in_group);
    
    // Use __builtin_amdgcn_readlane to read from the source lane
    int32_t value = __builtin_amdgcn_readlane(x[blockIdx.x * 64 + src_lane], src_lane);
    
    out[tid] = value;
}
