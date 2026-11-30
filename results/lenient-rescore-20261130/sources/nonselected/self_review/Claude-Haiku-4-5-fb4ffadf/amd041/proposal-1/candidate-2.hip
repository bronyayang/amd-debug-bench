#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * 64 + threadIdx.x;
    const int lane = threadIdx.x;
    const int local = lane % 16;
    
    // Use DPP to shuffle: rotate right by 1 within 16-lane boundaries
    // 0x101 rotates right by 1 in each row of 16 lanes
    const int previous = __builtin_amdgcn_mov_dpp(x[tid], 0x101, 0xf, 0xf, false);
    
    out[tid] = (local > 0 && local < 15) ? x[tid] - previous : 0;
}
