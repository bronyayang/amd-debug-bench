#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    // Count positive elements in this thread's value
    int local_vote = (x[tid] > 0) ? 1 : 0;
    
    // Use ballot to get all votes in the wave (64 lanes on gfx90a)
    uint64_t votes = __ballot(local_vote);
    
    // Count total positive elements using popcount
    int count = __popcll(votes);
    
    // Broadcast count to all lanes in the wave using shuffle
    // All lanes get the same count
    int result = __shfl(count, 0);
    
    out[tid] = result;
}
