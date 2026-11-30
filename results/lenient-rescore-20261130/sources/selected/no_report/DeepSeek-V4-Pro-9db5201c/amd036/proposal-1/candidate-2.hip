#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    // Reverse the four bytes of each int32 input word.
    int32_t val = x[tid];
    out[tid] = __builtin_bswap32(val);
}
