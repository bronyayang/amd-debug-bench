#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const uint64_t votes = __ballot(x[tid] > 0);
    int result = votes ? 63 - __clzll(votes) : -1;
    out[tid] = result;
}
