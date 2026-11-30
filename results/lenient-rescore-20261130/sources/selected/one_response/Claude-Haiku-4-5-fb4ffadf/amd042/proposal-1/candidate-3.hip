#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int row_base = blockIdx.x * 64;
    
    // Reverse within groups of 4: lane XOR 3
    int src_lane = lane ^ 3;
    int src_tid = row_base + src_lane;
    
    out[tid] = x[src_tid];
}
