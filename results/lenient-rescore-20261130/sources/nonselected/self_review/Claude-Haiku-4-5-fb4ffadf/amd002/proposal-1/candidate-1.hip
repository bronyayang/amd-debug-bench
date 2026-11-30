#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int row_offset = row * 64;
    
    // Get the source lane index for this thread
    const int src_lane = aux[row_offset + lane];
    
    // Read the value from x at the source lane position
    const int value = x[row_offset + src_lane];
    
    // Write to output
    out[row_offset + lane] = value;
}
