#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    
    // aux[tid] tells us which column in this row to read from x
    const int col_index = aux[tid];
    
    // Calculate the actual index into x for this row and column
    const int x_index = row * 64 + col_index;
    
    // Read from x at the indexed position and write to out
    out[tid] = x[x_index];
}
