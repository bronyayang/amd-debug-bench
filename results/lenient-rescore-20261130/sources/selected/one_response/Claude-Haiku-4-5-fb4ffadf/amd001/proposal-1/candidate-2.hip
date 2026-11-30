#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    // Count positive elements in this row
    uint64_t votes = __ballot(x[tid] > 0);
    int count = __popcll(votes);
    
    // Write the same count to all output lanes in this row
    out[tid] = count;
}
