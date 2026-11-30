#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;   // 0..63
    const int base = row * 64;

    __shared__ int32_t smem[64];

    // Load row into shared memory
    smem[lane] = x[base + lane];
    __syncthreads();

    // Read permuted value and write output
    int src_lane = aux[base + lane];
    out[base + lane] = smem[src_lane];
}
