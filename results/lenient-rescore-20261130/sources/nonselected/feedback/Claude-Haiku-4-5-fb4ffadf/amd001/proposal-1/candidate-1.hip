#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    // Count if this thread's element is positive
    int is_positive = (x[tid] > 0) ? 1 : 0;
    
    // Use ballot to get all votes in the wave
    uint64_t votes = __ballot(is_positive);
    
    // Count total positive elements in this row
    int count = __popcll(votes);
    
    // Write the count to all output lanes
    out[tid] = count;
}
