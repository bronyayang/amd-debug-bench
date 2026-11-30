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
    const int last_k = (split == plan.split_count - 1) ? plan.k : (split + 1) * plan.split_length;
    const int steps = (last_k - first_k + plan.tile_k - 1) / plan.tile_k;
    double acc = 0;
    for (int step = 0; step < steps; ++step) {
        for (int inner = 0; inner < plan.tile_k; ++inner) {
            const int k = first_k + step * plan.tile_k + inner;
            if (k < last_k) acc += a[row * plan.k + k] * b[k * plan.n + col];
        }
    }
    atomicAdd(out + index, alpha * acc);
}

__global__ void combine_splits(double* out, const double* temp, int size,
                               int split_count, double beta, const double* c) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < size) {
        double sum = 0;
        for (int s = 0; s < split_count; ++s) {
            sum += temp[s * size + i];
        }
        out[i] = sum + beta * c[i];
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    int m = int(p[0]);
    int n = int(p[1]);
    int split_count = int(p[4]);
    if (split_count == 1) return 0;
    size_t element_bytes = (size_t)m * n * split_count * sizeof(double);
    // Align to 256 bytes
    return (element_bytes + 255) / 256 * 256;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    const auto plan = make_plan(p);
    auto out = static_cast<double*>(output);
    const int count = plan.m * plan.n;
    const double alpha = double(p[5]) / 4.0;
    const double beta = double(p[6]) / 4.0;
    
    if (plan.split_count == 1) {
        // Single split: simple case
        initialize_output<<<(count + 255) / 256, 256, 0, stream>>>(
            static_cast<const double*>(z), out, count, beta);
        if (auto e = hipGetLastError()) return int(e);
        
        candidate_kernel<<<dim3((count + 255) / 256, 1), 256, 0, stream>>>(
            static_cast<const double*>(x), static_cast<const double*>(y), out, plan, alpha);
    } else {
        // Multiple splits: use temporary workspace
        auto temp = static_cast<double*>(workspace);
        
        // Clear temporary buffer
        hipMemsetAsync(temp, 0, count * plan.split_count * sizeof(double), stream);
        if (auto e = hipGetLastError()) return int(e);
        
        // Run split-K kernels to accumulate into temp
        candidate_kernel<<<dim3((count + 255) / 256, plan.split_count), 256, 0, stream>>>(
            static_cast<const double*>(x), static_cast<const double*>(y), temp, plan, alpha);
        if (auto e = hipGetLastError()) return int(e);
        
        // Combine results from temp buffer
        combine_splits<<<(count + 255) / 256, 256, 0, stream>>>(
            out, temp, count, plan.split_count, beta,
            static_cast<const double*>(z));
    }
    
    return int(hipGetLastError());
}
