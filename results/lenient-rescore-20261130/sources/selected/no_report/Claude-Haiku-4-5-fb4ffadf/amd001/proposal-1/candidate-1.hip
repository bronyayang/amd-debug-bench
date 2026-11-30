#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int base = blockIdx.x * 64;
    
    // Count positive elements: each lane votes if its element is positive
    uint64_t votes = __ballot(x[tid] > 0);
    
    // Count the number of positive elements (votes)
    int count = __builtin_popcountll(votes);
    
    // All lanes write the same count
    out[tid] = count;
}
