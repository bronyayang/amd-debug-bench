#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Compute the dot product of 4 int8 values, starting with INT_MAX - 512
    int32_t offset = INT_MAX - 512;
    int32_t result = __builtin_amdgcn_sdot4(x[tid], aux[tid], offset, true);
    
    out[tid] = result;
}
