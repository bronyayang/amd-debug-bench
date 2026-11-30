#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Get the ballot of all lanes with positive values
    const uint64_t votes = __ballot(x[tid] > 0);
    
    // Find the first set bit in the 64-bit ballot
    int result = -1;
    if (votes != 0) {
        result = __builtin_ctzll(votes);  // Count trailing zeros for 64-bit
    }
    
    out[tid] = result;
}
