#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Compute dot product of 4 int8 values packed in each int32
    // The accumulator starts at INT_MAX - 512, and saturation is enabled
    int32_t result = __builtin_amdgcn_sdot4(x[tid], aux[tid], INT_MAX - 512, true);
    
    out[tid] = result;
}
