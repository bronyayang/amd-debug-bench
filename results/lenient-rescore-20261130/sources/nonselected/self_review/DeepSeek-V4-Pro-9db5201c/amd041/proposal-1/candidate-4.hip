#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    __shared__ int32_t s_x[64];
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    s_x[threadIdx.x] = x[tid];
    __syncthreads();
    const int local = threadIdx.x & 15; // local lane within each 16-group
    if (local >= 1 && local <= 14) {
        out[tid] = x[tid] - s_x[threadIdx.x - 1];
    } else {
        out[tid] = 0;
    }
}
