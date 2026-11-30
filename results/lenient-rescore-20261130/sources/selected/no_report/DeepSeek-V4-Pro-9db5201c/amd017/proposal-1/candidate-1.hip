#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    extern __shared__ int32_t smem[];
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int idx = row * 64 + lane;
    
    // Read distance for this row (row-uniform)
    const int distance = aux[row * 64];
    
    // Load x values for this row into shared memory
    smem[lane] = x[idx];
    __syncthreads();
    
    // Compute output
    int32_t result = 0;
    if (lane >= distance) {
        result = smem[lane] - smem[lane - distance];
    }
    
    out[idx] = result;
}
