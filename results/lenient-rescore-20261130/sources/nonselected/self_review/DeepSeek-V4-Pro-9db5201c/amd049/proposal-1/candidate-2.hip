__global__ void candidate_kernel(const double* a, const double* b, double* out,
                                  GemmPlan plan, double alpha) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    const int split = blockIdx.y;
    if (index >= plan.m * plan.n) return;
    const int row = index / plan.n;
    const int col = index % plan.n;
    const int first_k = split * plan.split_length;
    if (first_k >= plan.k) return; // no work for this split
    const int end_k = min(first_k + plan.split_length, plan.k);
    // We'll keep tile loop but break if k >= end_k
    const int steps = (plan.split_length + plan.tile_k - 1) / plan.tile_k;
    double acc = 0;
    for (int step = 0; step < steps; ++step) {
        for (int inner = 0; inner < plan.tile_k; ++inner) {
            const int k = first_k + step * plan.tile_k + inner;
            if (k >= end_k) break; // done for this split
            acc += a[row * plan.k + k] * b[k * plan.n + col];
        }
    }
    atomicAdd(out + index, alpha * acc);
}
