#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    int32_t val = x[tid];
    out[tid] = ((val & 0xFF) << 24) | 
               ((val & 0xFF00) << 8) | 
               ((val & 0xFF0000) >> 8) | 
               ((val & 0xFF000000) >> 24);
}
