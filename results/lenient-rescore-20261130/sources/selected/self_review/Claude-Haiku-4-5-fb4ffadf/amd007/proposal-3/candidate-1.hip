#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Use __ballot for 64-bit voting (gfx90a supports full 64-bit ballot)
    unsigned long long votes = __ballot(x[tid] > 0);
    
    // Count the bits using the appropriate popcount for 64-bit
    int count = __builtin_popcountll(votes);
    
    // Broadcast this count to all lanes in the wave
    out[tid] = count;
}
