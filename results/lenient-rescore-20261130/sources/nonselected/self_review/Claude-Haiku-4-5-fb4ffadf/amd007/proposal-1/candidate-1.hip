#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Count positive values in this row using ballot across the full 64-lane wave
    uint64_t votes = __ballot64(x[tid] > 0);
    int count = __popc(static_cast<uint32_t>(votes & 0xFFFFFFFFU)) + 
                __popc(static_cast<uint32_t>((votes >> 32) & 0xFFFFFFFFU));
    
    // Write the same count to all lanes in this row
    out[tid] = count;
}
