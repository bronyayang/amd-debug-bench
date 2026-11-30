#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Check if this element is positive
    bool is_positive = (x[tid] > 0);
    
    // Ballot all positive checks across the wave
    uint64_t votes = __ballot(is_positive);
    
    // Count set bits
    int count = __popcll(votes);
    
    // All threads write the same count
    out[tid] = count;
}
