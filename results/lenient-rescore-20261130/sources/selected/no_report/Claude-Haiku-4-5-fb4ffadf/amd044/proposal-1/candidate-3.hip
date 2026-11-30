#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    int val = x[tid];
    
    // Reverse 4 values in each contiguous group of 4 lanes
    // Using XOR with 3 to swap within groups: (0,3), (1,2), (4,7), (5,6), etc.
    val = __shfl_xor(val, 3);
    
    out[tid] = val;
}
