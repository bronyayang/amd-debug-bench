#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Reverse four values in every contiguous four-lane group
    // XOR with 3 flips the last 2 bits, reversing within groups of 4
    int32_t value = x[tid];
    int32_t reversed = __shfl_xor(value, 3, 64);
    
    out[tid] = reversed;
}
