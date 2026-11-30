#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * 64 + threadIdx.x;
    const int lane = threadIdx.x;
    const int local = lane % 16;
    
    // Rotate right within each 16-lane group to get the previous element
    // DPP rotation: 0x111 means rotate right by 1 within rows of 16
    const int previous = __builtin_amdgcn_mov_dpp(x[tid], 0x111, 0xf, 0xf, false);
    
    // Output x[lane] - previous for lanes 1-14 within each group, else 0
    out[tid] = (local > 0 && local < 15) ? x[tid] - previous : 0;
}
