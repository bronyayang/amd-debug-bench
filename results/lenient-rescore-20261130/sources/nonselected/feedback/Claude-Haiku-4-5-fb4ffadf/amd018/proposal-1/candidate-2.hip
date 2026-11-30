#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int distance = aux[tid];
    const int next_lane = lane + distance;
    
    int result = 0;
    if (next_lane < 64) {
        const int next_val = __shfl_sync(0xFFFFFFFFFFFFFFFFUL, x[tid + distance], lane, 64);
        result = next_val - x[tid];
    }
    out[tid] = result;
}
