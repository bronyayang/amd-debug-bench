#include <hip/hip_runtime.h>
#include <stdint.h>
#include <stddef.h>

struct GatedPlan { int tokens, k, hidden, padded, outputs, layout, tile_rows; };

__device__ int weight_row(int column, bool up, GatedPlan p) {
    return p.layout ? column * 2 + int(up) : column + int(up) * p.hidden;
}

__global__ void candidate_kernel(const double* x, const double* weights, double* hidden,
                                  GatedPlan p) {
    const int cols_per_tile = p.tile_rows / 2;
    const int tile = blockIdx.x;
    const int column = tile * cols_per_tile + threadIdx.x;
    const int token = blockIdx.y;
    if (threadIdx.x >= cols_per_tile || column >= p.padded) return;
    double gate = 0.0, up = 0.0;
    if (column < p.hidden) {
        const size_t x_base = (size_t)token * p.k;
        const size_t g_base = (size_t)weight_row(column, false, p) * p.k;
        const size_t u_base = (size_t)weight_row(column, true, p) * p.k;
        for (int k = 0; k < p.k; ++k) {
            const double value = x[x_base + k];
            gate += value * weights[g_base + k];
            up += value * weights[u_base + k];
        }
    }
    hidden[(size_t)token * p.padded + column] = (gate > 0.0 ? gate : 0.0) * up;
}

__global__ void down_projection(const double* hidden, const double* down, double* out,
                                 GatedPlan p) {
    const int col = blockIdx.x * blockDim.x + threadIdx.x;
    const int token = blockIdx.y;
    if (col >= p.outputs) return;
    double acc = 0.0;
    const size_t h_base = (size_t)token * p.padded;
    for (int k = 0; k < p.padded; ++k) {
        acc += hidden[h_base + k] * down[(size_t)k * p.outputs + col];
    }
    out[(size_t)token * p.outputs + col] = acc;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    if (p[0] <= 0 || p[3] <= 0) return 0;
    return size_t(p[0]) * p[3] * sizeof(double);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    GatedPlan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), int(p[5]), int(p[6])};
    if (plan.tokens <= 0 || plan.outputs <= 0) return 0;

    const int cols_per_tile = plan.tile_rows / 2;
    if (cols_per_tile <= 0) return 0;

    const int tiles = (plan.padded + cols_per_tile - 1) / cols_per_tile;
    if (tiles > 0) {
        candidate_kernel<<<dim3(tiles, plan.tokens), 128, 0, stream>>>(
            static_cast<const double*>(x), static_cast<
