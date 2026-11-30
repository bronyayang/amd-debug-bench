#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * 64 + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Which 4-lane group does this lane belong to?
    int group = lane / 4;
    int pos = lane % 4;
    
    // The input position to read from (reverse within the group)
    int src_pos = group * 4 + (3 - pos);
    int src_tid = blockIdx.x * 64 + src_pos;
    
    out[tid] = x[src_tid];
}
