__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int base = blockIdx.x * 64;
    const int lane = threadIdx.x;   // correct lane for full wave64
    out[tid] = x[base + lane];
}
