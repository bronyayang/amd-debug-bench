#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void expert_routing_kernel(
    const double* __restrict__ x,
    const double* __restrict__ y,
    const double* __restrict__ z,
    double* __restrict__ out,
    int64_t tokens,
    int64_t experts,
    int64_t K,
    int64_t N)
{
    const int64_t n = static_cast<int64_t>(blockIdx.x) * blockDim.x + threadIdx.x;
    const int64_t t = static_cast<int64_t>(blockIdx.y) * blockDim.y + threadIdx.y;

    if (t >= tokens || n >= N) return;

    double total = 0.0;
    for (int64_t e = 0; e < experts; ++e) {
        double acc = 0.0;
        const double* y_ptr = y + (e * K) * N + n;
        const double* x_ptr = x + t * K;
        for (int64_t k = 0; k < K; ++k) {
            acc += x_ptr[k] * y_ptr[k * N];
        }
        total += z[t * experts + e] * acc;
    }
    out[t * N + n] = total;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    (void)p;
    return 0;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    (void
