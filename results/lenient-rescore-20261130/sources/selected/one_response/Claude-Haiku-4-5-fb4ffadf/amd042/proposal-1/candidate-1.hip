#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Within each group of 4 lanes, reverse the order
    // lane XOR 3 gives the reverse position within the group
    int target_lane = lane ^ 3;
    
    // Use __shfl_sync to exchange values between lanes
    int32_t value = __shfl_sync(0xFFFFFFFFFFFFFFFFULL, x[tid], target_lane, 64);
    
    out[tid] = value;
}
