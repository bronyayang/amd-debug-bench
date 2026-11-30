__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    // Which group of 4 does this lane belong to?
    int group = lane / 4;
    int pos_in_group = lane % 4;
    int reversed_pos = 3 - pos_in_group;
    int target_lane = group * 4 + reversed_pos;
    
    // Use __builtin_amdgcn_readlane to read from target lane
    int32_t value = x[tid];
    int32_t result = __shfl(value, target_lane, 64);
    
    out[tid] = result;
}
