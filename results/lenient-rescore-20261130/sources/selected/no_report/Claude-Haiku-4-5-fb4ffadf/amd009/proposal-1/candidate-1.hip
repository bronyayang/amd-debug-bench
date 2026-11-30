#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Find mask of all lanes with positive values
    const uint64_t votes = __ballot(x[tid] > 0);
    
    // Find the last (highest index) positive lane
    int result = -1;
    if (votes != 0) {
        // Find the highest set bit in the 64-bit mask
        // __clzll counts leading zeros in a 64-bit value
        result = 63 - __clzll(votes);
    }
    
    // Broadcast result to all lanes in the wave
    result = __shfl(result, 0);
    
    // Write the result
    out[tid] = result;
}
