#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

__global__ void moe_scatter_kernel(
    const double* __restrict__ x,
    const double* __restrict__ y,
    const double* __restrict__ z,
    double* __restrict__ out,
    int64_t tokens,
    int64_t experts,
    int64_t topk,
    int64_t width) {

    int64_t total = tokens * width;
    int64_t count = tokens * topk;

    for (int64_t idx = (int64_t)blockIdx.x * blockDim.x + threadIdx.x;
         idx < total;
         idx += (int64_t)blockDim.x * gridDim.x) {

        int64_t t = idx / width;
        int64_t d = idx % width;

        double x_val = x[idx];
        double sum = 0.0;

        for (int64_t j = 0; j < topk; ++j) {
            int64_t r = t * topk + j;
            int64_t exp_id = (int64_t)z[r];
            double weight = z[count + r];
            if (weight != 0.0) {
                sum += weight * x_val * y[exp_id * width + d];
            }
        }
        out[idx] = sum;
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    (void)p;
    return 0;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    (void)workspace;
