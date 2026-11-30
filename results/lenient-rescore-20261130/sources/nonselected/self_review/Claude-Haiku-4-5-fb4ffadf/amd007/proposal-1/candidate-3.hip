#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Use __ballot64 for 64-bit mask and __popcll for counting
    unsigned long long votes = __ballot64(x[tid] > 0);
    int count = __popcll(votes);
    
    // Write the same count to all lanes in this row
    out[tid] = count;
}
