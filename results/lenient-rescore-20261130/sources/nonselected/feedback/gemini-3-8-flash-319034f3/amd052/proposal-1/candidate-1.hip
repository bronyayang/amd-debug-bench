#include <hip/hip_runtime.h>
#include <stdint.h>

struct GatedPlan { int tokens, k, hidden, padded, outputs, layout, tile_rows; };

__device__ int weight_row(int column, bool up, GatedPlan p) {
    return p.layout ? column * 2 + int(up) : column + int(up) * p.hidden;
}

__global__ void candidate_kernel(const double* x, const double* weights, double* hidden,
                                  GatedPlan p) {
    const int col_tile = p.tile_rows / 2;
    const int column = blockIdx.x * col_tile + threadIdx.x;
    const int token = blockIdx.y;
    if (threadIdx.x >= col_tile || column >= p.padded) return;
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

__global__ void down_projection(const double* hidden, const double* down, double* out,
                                 GatedPlan p) {
    const int col = blockIdx.x * blockDim.x + threadIdx.x;
    const int token = blockIdx.y;
    if (col >= p.outputs) return;
    double acc = 0;
    for (int k = 0; k < p.padded; ++k) acc += hidden[token * p.padded + k] * down[k * p.outputs + col];
    out[token * p.outputs +
