#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Find which lanes have positive values
    const uint64_t votes = __ballot(x[tid] > 0);
    
    // Find the first set bit (1-indexed), subtract 1 for 0-indexed lane, -1 if none
    int first_positive_lane = __ffsll(votes) - 1;
    
    // Broadcast the result to all lanes in the wave
    int result = __shfl(first_positive_lane, 0);
    
    out[tid] = result;
}
