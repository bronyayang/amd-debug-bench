#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    // Count positive elements in this row using ballot
    uint64_t votes = __ballot_sync(0xFFFFFFFFFFFFFFFFULL, x[tid] > 0);
    int count = __popcll(votes);
    
    // All lanes in the wave write the same count
    out[tid] = count;
}
