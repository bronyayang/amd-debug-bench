#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan {
    int64_t m, n, d, v;
    int64_t ors, ocs, drs, dcs;
};

__global__ void preprocess(const double* o, const double* dout, double* delta, Plan p) {
    int64_t r = (int64_t)blockIdx.x * blockDim.x + threadIdx.x;
    if (r >= p.m) return;
    double sum = 0.0;
    for (int64_t j = 0; j < p.v; ++j) {
        sum += o[r * p.ors + j * p.ocs] * dout[r * p.drs + j * p.dcs];
    }
    delta[r] = sum;
}

__global__ void recompute(const double* qkv, double* prob, Plan p) {
    int64_t r = (int64_t)blockIdx.x * blockDim.x + threadIdx.x;
    if (r >= p.m) return;
    const double* k = qkv + p.m * p.d;
    double peak = -INFINITY, total = 0.0;
    for (int64_t t = 0; t < p.n; ++t) {
        double value = 0.0;
        for (int64_t j = 0; j < p.d; ++j) {
            value += qkv[r * p.d + j] * k[t * p.d + j];
        }
        value /= sqrt((double)p.d);
        prob[r * p.n + t] = value;
        peak = fmax(peak, value);
    }
    for (int64_t t = 0; t < p.n; ++t) {
        total += exp(prob[r * p.n + t] - peak);
    }
    for (int64_t t = 0; t < p.n; ++t) {
        prob[r * p.n + t] = exp(prob[r * p.n + t] - peak) / total;
    }
}

__device__ double ds(int64_t r, int64_t t, const double* v, const double* dout, const double* prob, const double* delta, Plan p) {
    double dp = 0.0;
    for (int64_t j = 0; j < p.v; ++j) {
        dp += dout[r * p.drs + j * p.dcs] * v[t * p.v + j];
    }
    return prob[r * p.n + t] * (dp - delta[r]) / sqrt((double)p.d);
}

__global__ void backward(const double* qkv, const double* dout, const double* work, double* out, Plan p) {
    int64_t i = (int64_t)blockIdx.x * blockDim.x + threadIdx.x;
    int64_t q_sz = p.m * p.d;
    int64_t k_sz = p.n * p.d;
    int64_t v_sz = p.n * p.v;
    int64_t total = q_sz + k_sz + v_sz;
    if (i >= total) return;

    const double* q = qkv;
    const double* k = q + q_sz;
    const double* v = k + k_sz;
    const double* delta = work;
    const double* prob = work + p.m;

    double value = 0.0;
    if (i < q_sz) {
        int64_t r = i / p.d;
        int64_t j = i % p.d;
        for (int64_t t = 0; t < p.n; ++t) {
            value += ds(r, t, v, dout, prob, delta, p) * k[t * p.d + j];
        }
    } else if (i < q_sz + k_sz) {
        int64_t rem = i - q_sz;
        int64_t t = rem / p.d;
        int64_t j = rem % p.d;
        for (int64_t r = 0; r < p.m; ++r) {
            value += ds(r, t, v, dout, prob, delta, p) * q[r * p.d + j];
        }
    } else {
        int64_t rem = i - q_sz - k_sz;
        int64_t t = rem / p.v;
        int64_t j = rem % p.v;
        for (int64_t r = 0; r < p.m; ++r) {
            value += prob[r * p.n + t] * dout[r * p.drs + j * p.dcs];
        }
    }
    out[i] = value;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    return (size_t)p[0] * ((size_t)p[1] + 1) * sizeof(double);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{p[0], p[1], p[2], p[3], p[4], p[5], p[6], p[7]};
    auto work = (double*)workspace;

    if (plan.m > 0) {
        preprocess<<<(plan.m + 63) / 64, 64, 0, stream>>>((const double*)y, (const double*)z, work, plan);
        recompute<<<(plan.m + 63) / 64, 64, 0, stream>>>((const double*)x, work + plan.m, plan);
    }
    int64_t total = plan.m * plan.d + plan.n * plan.d + plan.n * plan.v;
    if (total > 0) {
        backward<<<(total + 63) / 64, 64, 0, stream>>>((const double*)x, (const double*)z, work, (double*)output, plan);
    }
    return int(hipGetLastError());
}
