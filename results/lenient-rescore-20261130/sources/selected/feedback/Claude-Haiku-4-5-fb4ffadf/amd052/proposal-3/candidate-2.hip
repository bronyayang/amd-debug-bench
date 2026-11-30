#include <hip/hip_runtime.h>
#include <stdint.h>

struct GatedPlan { int tokens, k, hidden, padded, outputs, layout, tile_rows; };

__device__ int weight_row(int column, bool up, GatedPlan p) {
    return p.layout ? column * 2 + int(up) : column + int(up) * p.hidden;
}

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
        hidden[token * p.padded + column] = (gate > 0 ? gate : 0) * up;
    } else {
        hidden[token * p.padded + column] = 0.0;
    }
}

__global__ void down_projection(const double* hidden, const double* down, double* out,
                                 GatedPlan p) {
    const int col = blockIdx.x * blockDim.x + threadIdx.x;
    const int token = blockIdx.y;
    if (col >= p.outputs) return;
    double acc = 0;
    for (int k = 0; k < p.padded; ++k) acc += hidden[token * p.padded + k] * down[k * p.outputs + col];
    out[token * p.outputs + col] = acc;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    return size_t(p[0]) * p[3] * sizeof(double);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    GatedPlan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), int(p[5]), int(p[6])};
    const int physical_rows = 2 * plan.hidden + (plan.padded - plan.hidden);
    const int tiles = (physical_rows + plan.tile_rows - 1) / plan.tile_rows;
    candidate_kernel<<<dim3(tiles, plan.tokens), 128, 0, stream>>>(
        static_cast<const double*>(x), static_cast<const double*>(y), static_cast<double*>(workspace), plan);
    if (auto e = hipGetLastError()) return int(e);
    down_projection<<<dim3((plan.outputs + 127) / 128, plan.tokens), 128, 0, stream>>>(
        static_cast<const double*>(workspace), static_cast<const double*>(z), static_cast<double*>(output), plan);
    return int(hipGetLastError());
}
