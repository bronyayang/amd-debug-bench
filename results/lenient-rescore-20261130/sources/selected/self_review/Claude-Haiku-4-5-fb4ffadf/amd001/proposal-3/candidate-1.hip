#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Ballot to find which lanes have positive values
    uint64_t votes = __ballot_sync(0xFFFFFFFFFFFFFFFFULL, x[tid] > 0);
    
    // Count the positive values
    int count = __popcll(votes);
    
    // Write the count to all output positions in this row
    out[tid] = count;
}
