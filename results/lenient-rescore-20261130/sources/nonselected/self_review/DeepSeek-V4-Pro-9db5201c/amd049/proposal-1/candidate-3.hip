#include <hip/hip_runtime.h>
#include <stdint.h>

struct GemmPlan {
    int m, n, k, tile_k, split_count, split_length;
};

static GemmPlan make_plan(const int64_t* p) {
    GemmPlan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), 0};
    plan.split_length = (plan.k + plan.split_count - 1) / plan.split_count;
    return plan;
}

__global__ void initialize_output(const double* c, double* out, int size, double beta) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < size) out[i] = beta * c[i];
}

__global__ void candidate_kernel(const double* a, const double* b, double* out,
                                  GemmPlan plan, double alpha) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    const int split = blockIdx.y;
    if (index >= plan.m * plan.n) return;
    const int row = index / plan.n;
    const int col = index % plan.n;
    const int first_k = split * plan.split_length;
    if (first_k >= plan.k) return;                 // no work for this split
    const int end_k = min(first_k + plan.split_length, plan.k);
    const int steps = (plan.split_length + plan.tile_k - 1) / plan.tile_k;
    double acc = 0.0;
    for (int step = 0; step < steps; ++step) {
        for (int inner = 0; inner < plan.tile_k; ++inner) {
            const int k = first_k + step * plan.tile_k + inner;
            if (k >= end_k) break;                 // strictly inside the assigned chunk
            acc += a[row * plan.k + k] * b[k * plan.n + col];
        }
    }
    atomicAdd(out + index, alpha * acc);
}

extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void*, const int64_t* p, hipStream_t stream) {
    const auto plan = make_plan(p);
    auto out = static_cast<double*>(output);
    const int count = plan.m * plan.n;
    initialize_output<<<(count + 255) / 256, 256, 0, stream>>>(
        static_cast<const double*>(z), out, count, double(p[6]) / 4.0);
    if (auto e = hipGetLastError()) return int(e);
    candidate_kernel<<<dim3((count + 255) / 256, plan.split_count), 256, 0, stream>>>(
        static_cast<const double*>(x), static_cast<const double*>(y), out, plan,
        double(p[5]) / 4.0);
    return int(hipGetLastError());
}
