#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int base = row * 64;
    
    // Per-lane weight from aux
    const int weight = aux[base + lane];
    int value = x[base + lane] * weight;
    
    // Shared memory reduction across all 64 threads
    __shared__ int32_t partial[64];
    partial[lane] = value;
    __syncthreads();
    
    // Full 64-lane reduction
    for (int stride = 32; stride > 0; stride >>= 1) {
        if (lane < stride) {
            partial[lane] += partial[lane + stride];
        }
        __syncthreads();
    }
    
    // Broadcast sum to all lanes
    out[base + lane] = partial[0];
}
