#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= n) return;
    const int lane = threadIdx.x % 64;
    const int base = blockIdx.x * 64;
    const int distance = aux[base];
    const int val = x[tid];
    const int next = __shfl_down(val, distance, 64);
    out[tid] = (lane + distance < 64) ? (next - val) : 0;
}
