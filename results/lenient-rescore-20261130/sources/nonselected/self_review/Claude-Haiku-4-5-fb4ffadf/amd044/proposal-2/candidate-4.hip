#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    int32_t value = x[tid];
    int pos = lane & 3;
    int rev_pos = 3 - pos;
    int rotation = (rev_pos - pos + 4) % 4;
    int dpp_ctrl = 0x90 | rotation;
    
    out[tid] = __builtin_amdgcn_update_dpp(value, value, dpp_ctrl, 0xf, 0x5, false);
}
