#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Within each group of 4 lanes, reverse the order
    // Group ID: lane / 4
    // Position within group: lane % 4
    // Target lane in group: (lane & ~3) + (3 - (lane & 3))
    // Which is: lane ^ 3 (XOR with 3 reverses within groups of 4)
    
    int32_t value = x[tid];
    
    // Use XOR shuffle to reverse within each group of 4
    // XOR with 3 flips the last 2 bits: 0↔3, 1↔2
    int32_t reversed = __shfl_xor(value, 3, 64);
    
    out[tid] = reversed;
}
