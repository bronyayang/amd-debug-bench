#include <hip/hip_runtime.h>
#include <stdint.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    // reversed position within 4-lane group
    int group_base = lane & ~3;
    int rev_lane = group_base + (3 - (lane & 3));
    int val = x[tid];
    out[tid] = __builtin_amdgcn_ds_bpermute(rev_lane << 2, val);
}
