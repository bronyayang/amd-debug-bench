#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Get ballot of which lanes have positive values
    const uint64_t votes = __ballot(x[tid] > 0);
    
    // Create a mask for all lanes strictly before this lane
    // For lane i, we want bits 0 to i-1 set (if i > 0)
    uint64_t mask = (lane == 0) ? 0ULL : ((1ULL << lane) - 1ULL);
    
    // AND the votes with the mask to get only positives before this lane
    uint64_t votes_before = votes & mask;
    
    // Count the set bits in votes_before
    // Split into low and high 32-bit parts
    uint32_t low = static_cast<uint32_t>(votes_before);
    uint32_t high = static_cast<uint32_t>(votes_before >> 32);
    
    // mbcnt_lo counts bits in low part, starting with initial value 0
    // mbcnt_hi counts bits in high part, starting with the result from mbcnt_lo
    uint32_t count = __builtin_amdgcn_mbcnt_lo(low, 0);
    count = __builtin_amdgcn_mbcnt_hi(high, count);
    
    out[tid] = count;
}
