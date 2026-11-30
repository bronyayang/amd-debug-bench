#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int row_offset = row * 64;
    
    // Read the target lane index from aux[row, lane]
    const int target_lane = aux[row_offset + lane];
    
    // Read from x[row, target_lane]
    const int32_t value = x[row_offset + target_lane];
    
    // Write to out[row, lane]
    out[row_offset + lane] = value;
}
