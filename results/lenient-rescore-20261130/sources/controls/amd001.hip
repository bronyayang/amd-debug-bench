#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    if (row >= n) return;  // uniform across the block
    const int tid = row * 64 + lane;
    int v = (lane < 64) ? x[tid] : 0;
    unsigned long long votes = __ballot64(v > 0);
    if (lane < 64) {
        out[tid] = (int32_t)__popcll(votes);
    }
}
