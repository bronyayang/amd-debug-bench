#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;          // one 64‑thread block per row
    const int lane = threadIdx.x;       // 0..63 (wave_size = 64)
    const int base = row * 64;

    __shared__ int32_t smem[64];

    // Load the entire row cooperatively
    smem[lane] = x[base + lane];
    __syncthreads();

    // Gather the value according to the permutation
    int src_lane = aux[base + lane];
    out[base + lane] = smem[src_lane];
}
