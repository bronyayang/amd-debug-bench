__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    
    int32_t value = x[tid];
    
    int group = lane / 4;
    int pos_in_group = lane % 4;
    int reversed_pos = 3 - pos_in_group;
    int target_lane = group * 4 + reversed_pos;
    
    // Shuffle to get value from target lane
    out[tid] = __builtin_amdgcn_mov_dpp(value, value, 
                                         (target_lane & 0x3), 0xf, 0x5, false);
}
