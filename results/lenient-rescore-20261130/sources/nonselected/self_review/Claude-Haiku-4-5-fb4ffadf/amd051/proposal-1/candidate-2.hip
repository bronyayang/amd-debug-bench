#include <hip/hip_runtime.h>
#include <stdint.h>

struct RoutePlan { int tokens, experts, k, n, tiles, groups; };

__device__ int schedule_tile(int linear, int total, int groups) {
    const int cluster = linear % groups;
    const int local = linear / groups;
    const int quotient = total / groups;
    return cluster * quotient + local;
}

__global__ void clear_result(double* out, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) out[i] = 0;
}

__global__ void candidate_kernel(const double* tokens, const double* weights,
                                  const double* routes, double* partial, RoutePlan p) {
    const int work = schedule_tile(blockIdx.x, p.experts * p.tiles, p.groups);
    const int expert = work / p.tiles;
    const int tile_idx = work % p.tiles;
    const int column = tile_idx * 16 + threadIdx.x % 16;
    
    // Process all tokens, iterating through the threadblock
    for (int token = threadIdx.x / 16; token < p.tokens; token += blockDim.x / 16) {
        if (expert >= p.experts || column >= p.n) continue;
        double acc = 0;
        for (int k = 0; k < p.k; ++k)
            acc += tokens[token * p.k + k] * weights[(expert * p.k + k) * p.n + column];
        partial[(expert * p.tokens + token) * p.n + column] = acc * routes[token * p.experts + expert];
    }
}

__global__ void combine_experts(const double* partial, double* out, RoutePlan p) {
    const int work = schedule_tile(blockIdx.x, p.experts * p.tiles, p.groups);
    const int expert = work / p.tiles;
    const int tile_idx = work % p.tiles;
    const int column = tile_idx * 16 + threadIdx.x % 16;
    
    // Process all tokens, iterating through the threadblock
    for (int token = threadIdx.x / 16; token < p.tokens; token += blockDim.x / 16) {
        if (expert >= p.experts || column >= p.n) continue;
        atomicAdd(out + token * p.n + column, partial[(expert * p.tokens + token) * p.n + column]);
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    return size_t(p[0]) * p[1] * p[3] * sizeof(double);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    RoutePlan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int((p[3] + 15) / 16), int(p[4])};
    auto out = static_cast<double*>(output);
    auto partial = static_cast<double*>(workspace);
    clear_result<<<(plan.tokens * plan.n + 255) / 256, 256, 0, stream>>>(out, plan.tokens * plan.n);
    if (auto e = hipGetLastError()) return int(e);
    candidate_kernel<<<plan.experts * plan.tiles, 256, 0, stream>>>(
        static_cast<const double*>(x), static_cast<const double*>(y), static_cast<const double*>(z), partial, plan);
    if (auto e = hipGetLastError()) return int(e);
    combine_experts<<<plan.experts * plan.tiles, 256, 0, stream>>>(partial, out, plan);
    return int(hipGetLastError());
}
