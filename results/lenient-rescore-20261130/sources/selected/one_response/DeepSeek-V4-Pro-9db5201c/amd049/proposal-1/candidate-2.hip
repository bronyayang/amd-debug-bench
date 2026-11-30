__global__ void candidate_kernel(const double* a, const double* b, double* out,
                                  GemmPlan plan, double alpha) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    const int split = blockIdx.y;
    if (index >= plan.m * plan.n) return;
    const int row = index / plan.n;
    const int col = index % plan.n;
    const int first_k = split * plan.split_length;
    const int last_k = min(first_k + plan.split_length, plan.k);
    double acc = 0;
    for (int k = first_k; k < last_k; ++k) {
        acc += a[row * plan.k + k] * b[k * plan.n + col];
    }
    atomicAdd(out + index, alpha * acc);
}
