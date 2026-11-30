#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    int32_t value = x[tid];
    int pos_in_group = lane % 4;
    
    // Reverse within 4-lane group: 0<->3, 1<->2
    int32_t result;
    if (pos_in_group == 0) {
        result = __builtin_amdgcn_update_dpp(value, value, 0x93, 0xf, 0x5, false);
    } else if (pos_in_group == 1) {
        result = __builtin_amdgcn_update_dpp(value, value, 0x92, 0xf, 0x5, false);
    } else if (pos_in_group == 2) {
        result = __builtin_amdgcn_update_dpp(value, value, 0x91, 0xf, 0x5, false);
    } else {
        result = __builtin_amdgcn_update_dpp(value, value, 0x90, 0xf, 0x5, false);
    }
    
    out[tid] = result;
}
