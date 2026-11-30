#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;  // lane in [0, 63]
    
    // Global thread index for output
    const int tid = row * 64 + lane;
    
    // Get the column index for this lane from aux
    // aux is indexed as [row, lane]
    const int aux_idx = row * 64 + lane;
    const int col = aux[aux_idx];
    
    // Read from x[row, col]
    const int x_idx = row * 64 + col;
    out[tid] = x[x_idx];
}
