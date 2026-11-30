#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    int32_t value = x[tid];
    
    // Position within 4-lane group
    int pos_in_group = lane & 3;
    int reversed_pos = 3 - pos_in_group;
    
    // DPP control: 0x90 | reversed_pos
    // This performs shuffle within each 4-lane group
    int dpp_ctrl = 0x90 | reversed_pos;
    
    out[tid] = __builtin_amdgcn_update_dpp(value, value, dpp_ctrl, 0xf, 0x5, false);
}
