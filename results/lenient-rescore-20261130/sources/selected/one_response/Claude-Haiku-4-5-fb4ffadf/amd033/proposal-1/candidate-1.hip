#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Compute the dot product of 4 int8 values
    int32_t dot_result = __builtin_amdgcn_sdot4(x[tid], aux[tid], 0, false);
    
    // Add INT_MAX - 512 with overflow clamping
    int32_t offset = INT_MAX - 512;
    
    // Check for overflow: if dot_result > 0 and offset > INT_MAX - dot_result
    // then dot_result + offset > INT_MAX, so clamp to INT_MAX
    // Similarly for underflow
    int32_t result;
    if (dot_result > 0 && offset > INT_MAX - dot_result) {
        // Overflow
        result = INT_MAX;
    } else if (dot_result < 0 && offset < INT_MIN - dot_result) {
        // Underflow
        result = INT_MIN;
    } else {
        result = dot_result + offset;
    }
    
    out[tid] = result;
}
