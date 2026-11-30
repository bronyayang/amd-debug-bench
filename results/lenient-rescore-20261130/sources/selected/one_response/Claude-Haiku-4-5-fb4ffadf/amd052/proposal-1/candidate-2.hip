__global__ void candidate_kernel(const double* x, const double* weights, double* hidden,
                                  GatedPlan p) {
    const int tile = blockIdx.x;
    const int column = tile * (p.tile_rows / 2) + threadIdx.x;
    const int token = blockIdx.y;
    if (threadIdx.x >= p.tile_rows / 2 || column >= p.padded) return;
    double gate = 0, up = 0;
    if (column < p.hidden) {
        for (int k = 0; k < p.k; ++k) {
            const double value = x[token * p.k + k];
            gate += value * weights[weight_row(column, false, p) * p.k + k];
            up += value * weights[weight_row(column, true, p) * p.k + k];
        }
    }
    hidden[token * p.padded + column] = (gate > 0 ? gate : 0) * up;
}
