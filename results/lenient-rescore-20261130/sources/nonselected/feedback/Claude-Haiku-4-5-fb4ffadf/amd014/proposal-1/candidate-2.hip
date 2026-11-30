#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int row_start = row * 64;
    
    // Read x[row, aux[row, lane]] and write to out[row, lane]
    int aux_idx = aux[tid];
    out[tid] = x[row_start + aux_idx];
}
