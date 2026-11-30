#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    int dot_result = __builtin_amdgcn_sdot4(x[tid], aux[tid], 0, false);
    int8_t dot_as_int8 = (int8_t)dot_result;
    uint32_t top_byte = ((uint32_t)x[tid]) >> 24;
    
    out[tid] = (int32_t)dot_as_int8 + (int32_t)top_byte;
}
