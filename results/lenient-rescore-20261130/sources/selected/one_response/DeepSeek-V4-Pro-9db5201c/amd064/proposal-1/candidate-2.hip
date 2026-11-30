#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int m,n,k,block,scale_layout,backend; };

__device__ double scale_at(const double* scales, int r, int kb, Plan p) {
    int blocks = (p.k + p.block - 1) / p.block;
    return p.scale_layout ? scales[kb * p.m + r] : scales[r * blocks + kb];
}

__global__ void dequantize(const double* a, const double* scale, double* decoded, Plan p) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < p.m * p.k)
        decoded[i] = a[i] * scale_at(scale, i / p.k, (i % p.k) / p.block, p);
}

__global__ void gemm(const double* a, const double* b, const double* scale, double* out, Plan p) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= p.m * p.n) return;
    double sum = 0.0;
    for (int q = 0; q < p.k; ++q) {
        double v = a[(i / p.n) * p.k + q];
        if (p.backend == 0)
            v *= scale_at(scale, i / p.n, q / p.block, p);
        sum += v * b[q * p.n + i % p.n];
    }
    out[i] = sum;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    // workspace required only for the materialized dequantized A matrix
    // Return enough bytes so that any alignment (up to 256 bytes) can be satisfied.
    size_t bytes = (size_t)p[0] * (size_t)p[2] * 8;
    // round up to a multiple of 256 to satisfy the 256-byte alignment requirement
    return (bytes + 255) & ~(size_t)255;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), int(p[5])};
    const double* a = (const double*)x;
    if (plan.backend) {
        dequantize<<<(plan.m * plan.k + 127) / 128, 128, 0, stream>>>(
            a, (const double*)z, (double*)workspace, plan);
        a = (const double*)workspace;
    }
    gemm<<<(plan.m * plan.n + 127) / 128, 128, 0, stream>>>(
        a, (const double*)y, (const double*)z, (double*)output, plan);
    return int(hipGetLastError());
}
