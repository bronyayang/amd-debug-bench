__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    __shared__ int32_t smem[64];
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int base = row * 64;
    
    // Load x[row, lane] into shared memory
    smem[lane] = x[base + lane];
    __syncthreads();
    
    // Read from the lane specified by aux
    const int src_lane = aux[tid];
    out[tid] = smem[src_lane];
}
