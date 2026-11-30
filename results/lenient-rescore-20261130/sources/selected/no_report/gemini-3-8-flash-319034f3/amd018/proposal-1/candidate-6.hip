__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if (tid >= n) return;
    const int lane = threadIdx.x % 64;
    const int base = blockIdx.x * 64;
    const int distance = aux[base];
    const int cur = x[tid];
    const int next = __shfl_down(cur, distance, 64);
    out[tid] = (lane + distance < 64) ? (next - cur) : 0;
}
