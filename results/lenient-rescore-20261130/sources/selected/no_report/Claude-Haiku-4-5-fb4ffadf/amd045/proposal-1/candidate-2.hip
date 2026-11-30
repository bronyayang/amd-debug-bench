#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * 64 + threadIdx.x;
    const int lane = threadIdx.x;
    const int lane_in_group = lane % 16;
    
    // Reverse within each 16-lane group using __shfl_xor
    // XOR with 15 swaps: lane i with lane (15-i) in same group
    int32_t value = x[tid];
    int32_t reversed_value = __shfl_xor(value, 15);
    
    out[tid] = reversed_value;
}
