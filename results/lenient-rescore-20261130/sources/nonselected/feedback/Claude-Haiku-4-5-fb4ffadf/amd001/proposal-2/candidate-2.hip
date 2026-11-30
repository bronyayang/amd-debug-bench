#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Count if this thread's element is positive
    uint64_t votes = __ballot(x[tid] > 0);
    
    // Count total positive elements in this row
    int count = __builtin_popcountll(votes);
    
    // Write the count to all output lanes
    out[tid] = count;
}
