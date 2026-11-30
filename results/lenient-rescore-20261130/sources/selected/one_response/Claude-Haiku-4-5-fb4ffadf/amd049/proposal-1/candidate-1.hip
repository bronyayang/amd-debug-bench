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
                                  GemmPlan plan, double alpha, int is_reduction) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    if (index >= plan.m * plan.n) return;
    
    const int row = index / plan.n;
    const int col = index % plan.n;
    const int split = blockIdx.y;
    
    // Determine which K range this split handles
    const int first_k = split * plan.split_length;
    const int last_k = (split + 1 == plan.split_count) ? plan.k : (split + 1) * plan.split_length;
    
    if (first_k >= plan.k) return;  // This split has no work
    
    double acc = 0;
    for (int k = first_k; k < last_k; ++k) {
        acc += a[row * plan.k + k] * b[k * plan.n + col];
    }
    
    if (is_reduction) {
        // Add to output (all splits contribute to same output element)
        atomicAdd(out + index, alpha * acc);
    } else {
        // Single split case or reduction done separately
        if (split == 0) {
            out[index] = alpha * acc;
        }
    }
}

__global__ void reduce_splits(double* out, const double* workspace, int size, 
                              GemmPlan plan, double alpha) {
    const int index = blockIdx.x * blockDim.x + threadIdx.x;
    if (index >= size) return;
    
    double sum = 0;
    for (int s = 0; s < plan.split_count; ++s) {
        sum += workspace[s * size + index];
    }
    out[index] += alpha * sum;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    int m = int(p[0]);
    int n = int(p[1]);
    int split_count = int(p[4]);
    if (split_count <= 1) return 0;
    return (size_t)m * n * split_count * sizeof(double);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    const auto plan = make_plan(p);
    auto out = static_cast<double*>(output);
    const int count = plan.m * plan.n;
    
    initialize_output<<<(count + 255) / 256, 256, 0, stream>>>(
        static_cast<const double*>(z), out, count, double(p[6]) / 4.0);
    if (auto e = hipGetLastError()) return int(e);
    
    if (plan.split_count <= 1) {
        // Single split: compute directly into output
        candidate_kernel<<<dim3((count + 255) / 256, 1), 256, 0, stream>>>(
            static_cast<const double*>(x), static_cast<const double*>(y), out, plan,
            double(p[5]) / 4.0, 0);
    } else {
        // Multiple splits: use workspace for partial results
        auto ws = static_cast<double*>(workspace);
        
        // Compute partial results for each split into workspace
        candidate_kernel<<<dim3((count + 255) / 256, plan.split_count), 256, 0, stream>>>(
            static_cast<const double*>(x), static_cast<const double*>(y), ws, plan,
            1.0, 1);  // Store partial results with alpha=1
        if (auto e = hipGetLastError()) return int(e);
        
        // Reduce all splits and add to output
        reduce_splits<<<(count + 255) / 256, 256, 0, stream>>>(
            out, ws, count, plan, double(p[5]) / 4.0);
    }
    
    return int(hipGetLastError());
}
