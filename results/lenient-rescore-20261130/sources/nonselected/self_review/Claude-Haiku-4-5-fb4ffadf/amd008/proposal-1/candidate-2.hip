#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Get the ballot of all lanes with positive values
    const uint64_t votes = __ballot(x[tid] > 0);
    
    // __ffsll returns 1-based position, so subtract 1 to get 0-based index
    // If no bits set, it returns 0, so result becomes -1
    out[tid] = __ffsll(votes) - 1;
}
