#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    // Compute the reversed lane inside the 4‑lane group.
    const int group_base = lane & ~3;
    const int rev_lane  = group_base + (3 - (lane & 3));
    // Read the element to be shuffled.
    const int val = x[tid];
    // bpermute: first argument is the lane index * 4 (byte offset),
    // second argument is the value provided by this lane.
    out[tid] = __builtin_amdgcn_ds_bpermute(rev_lane << 2, val);
}
