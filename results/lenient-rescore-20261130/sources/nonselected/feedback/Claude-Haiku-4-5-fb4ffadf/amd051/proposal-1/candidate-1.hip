#include <hip/hip_runtime.h>
#include <stdint.h>

struct RoutePlan { int tokens, experts, k, n, tiles, groups; };

__global__ void bench_kernel(const double* tokens, const double* weights,
                              const double* routes, double* out, RoutePlan p) {
    // out[token * N + col] = sum over experts of (routes[token * experts + expert] * 
    //                        sum over k of (tokens[token * K + k] * weights[expert * K * N + k * N + col]))
    
    const int token = blockIdx.x;
    const int col = threadIdx.x;
    
    if (token >= p.tokens || col >= p.n) return;
    
    double result = 0.0;
    
    for (int expert = 0; expert < p.experts; ++expert) {
        double route_weight = routes[token * p.experts + expert];
        double expert_contrib = 0.0;
        
        for (int k = 0; k < p.k; ++k) {
            expert_contrib += tokens[token * p.k + k] * weights[expert * p.k * p.n + k * p.n + col];
        }
        
        result += route_weight * expert_contrib;
    }
    
    out[token * p.n + col] = result;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    return 0; // No workspace needed with direct computation
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    RoutePlan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int((p[3] + 15) / 16), int(p[4])};
    auto out = static_cast<double*>(output);
    
    bench_kernel<<<plan.tokens, plan.n, 0, stream>>>(
        static_cast<const double*>(x), static_cast<const double*>(y), static_cast<const double*>(z), out, plan);
    
    return int(hipGetLastError());
}
