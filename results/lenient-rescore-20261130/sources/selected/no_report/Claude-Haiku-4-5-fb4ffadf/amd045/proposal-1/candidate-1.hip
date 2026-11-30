#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * 64 + threadIdx.x;
    const int lane = threadIdx.x;
    
    // Determine which group of 16 this lane belongs to
    const int group = lane / 16;
    const int lane_in_group = lane % 16;
    
    // The lane to exchange with (reverse within group of 16)
    const int reversed_lane_in_group = 15 - lane_in_group;
    const int reversed_lane = group * 16 + reversed_lane_in_group;
    
    // Use __shfl_sync to exchange values
    // XOR with 15 within each 16-lane group achieves the reversal
    int32_t value = x[tid];
    int32_t reversed_value = __shfl_xor(value, 15 ^ lane_in_group);
    
    out[tid] = reversed_value;
}
