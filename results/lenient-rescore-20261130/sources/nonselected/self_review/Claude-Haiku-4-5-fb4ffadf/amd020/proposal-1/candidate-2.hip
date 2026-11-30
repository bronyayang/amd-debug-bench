#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int tid = row * 64 + lane;
    
    // aux[tid] contains the column index to read from x for this position
    int col = aux[tid];
    
    // Read from x[row][col] and write to out[row][lane]
    out[tid] = x[row * 64 + col];
}
