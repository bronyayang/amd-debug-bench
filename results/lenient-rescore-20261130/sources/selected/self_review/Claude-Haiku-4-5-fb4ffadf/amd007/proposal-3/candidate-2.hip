#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Count positive values in this row using ballot across all 64 lanes
    unsigned long long votes = __ballot(x[tid] > 0);
    
    // Count set bits in the full 64-bit result
    int count = __builtin_popcountll(votes);
    
    // Write the same count to all lanes in this row
    out[tid] = count;
}
