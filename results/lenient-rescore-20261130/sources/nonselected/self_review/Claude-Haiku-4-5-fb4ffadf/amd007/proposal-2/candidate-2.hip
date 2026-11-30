#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Count positive values across all 64 lanes in this wave/block
    uint64_t votes = __ballot64(x[tid] > 0);
    
    // Count set bits in the 64-bit mask using builtin
    int count = __builtin_popcountll(votes);
    
    // Write the same count to all output positions in this row
    out[tid] = count;
}
