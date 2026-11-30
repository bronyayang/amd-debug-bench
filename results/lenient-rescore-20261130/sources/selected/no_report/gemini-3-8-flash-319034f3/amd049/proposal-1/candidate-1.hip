#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void gemm_kernel(const double* __restrict__ a,
                            const double* __restrict__ b,
                            const double* __restrict__ c,
                            double* __restrict__ out,
                            int64_t m, int64_t n, int64_t k_dim,
                            double alpha, double beta) {
    const int64_t col = (int64_t)blockIdx.x * blockDim.x + threadIdx.x;
    const int64_t row = (int64_t)blockIdx.y * blockDim.y + threadIdx.y;

    if (row >= m || col >= n) return;

    double acc = 0.0;
    const double* a_row = a + row * k_dim;
    const double* b_col = b + col;

    for (int64_t k = 0; k < k_dim; ++k) {
        acc += a_row[k] * b_col[k * n];
    }

    const int64_t idx = row * n + col;
    double c_val = (beta != 0.0 && c != nullptr) ? (beta * c[idx]) : 0.0;
    out[idx] = alpha * acc + c_val;
}

extern "C" size_t bench_workspace_bytes(const int64_t*) {
    return 0;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void*, const int64_t* p, hipStream_t stream) {
    const int64_t m = p[0];
    const int64_t n = p[1];
    const int64_t k = p[2];
    const double alpha = (double)p[5] / 4.0;
    const double beta = (double)p[6] / 4.0;

    auto a = static_cast<const double*>(x);
    auto b = static_cast<const double*>(y);
    auto c = static_cast<const double*>(z);
    auto out = static_cast<double*>(output);

    dim3 block(16, 16);
    dim3 grid((unsigned int)((n + block.x - 1)
