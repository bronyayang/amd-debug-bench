__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    int group = lane / 4;
    int pos_in_group = lane % 4;
    int reversed_pos = 3 - pos_in_group;
    int target_lane = group * 4 + reversed_pos;
    
    int32_t value = __builtin_amdgcn_readlane(x[tid], target_lane);
    out[tid] = value;
}
