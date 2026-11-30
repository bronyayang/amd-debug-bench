#include <hip/hip_runtime.h>
#include <stdint.h>

struct RoutePlan { int tokens, experts, k, n, tiles, groups; };

// Evenly distribute 'total' items among 'groups' groups, then map a linear
// block index to a work item so that every item [0..total-1] is covered
// exactly once in the range of launched blocks.
__device__ int schedule_tile(int linear, int total, int groups) {
    // The kernel launches more blocks than total to guarantee full coverage.
    // Blocks with linear >= total are guarded out by the calling kernel.
    int items_per_group = (total + groups - 1) / groups;
    int group = linear % groups;
    int idx_in_group = linear / groups;
    int work = group * items_per_group + idx_in_group;
    return work;
}

__global__ void clear_result(double* out, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) out[i] = 0;
}

__global__ void candidate_kernel(const double* tokens, const double* weights,
                                  const double* routes, double* partial, RoutePlan p) {
    int total = p.experts * p.tiles;
    int work = schedule_tile(blockIdx.x, total, p.groups);
    // Guard against the extra blocks we launch to ensure full coverage.
    if (work >= total) return;
    const int expert = work / p.tiles;
    const int column = (work % p.tiles) * 16 + threadIdx.x % 16;
    const int token = threadIdx.x / 16;
    if (expert >= p.experts || token >= p.tokens || column >= p.n) return;
    double acc = 0;
    for (int k = 0; k < p.k; ++k)
        acc += tokens[token * p.k + k] * weights[(expert * p.k + k) * p.n + column];
    partial[(expert * p.tokens + token) * p.n + column] = acc * routes[token * p.experts + expert];
}

__global__ void combine_experts(const double* partial, double* out, RoutePlan p) {
    int total = p.experts * p.tiles;
    int work = schedule_tile(blockIdx.x, total, p.groups);
    if (work >= total) return;
    const int expert = work / p.tiles;
    const int column = (work % p.tiles) * 16 + threadIdx.x % 16;
    const int token = threadIdx.x / 16;
    if (expert >= p.experts || token >= p.tokens || column >= p.n) return;
    atomicAdd(out + token * p.n + column, partial[(expert * p.tokens + token) * p.n + column]);
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    // p[0]=tokens, p[1]=experts, p[3]=N
    return size_t(p[0]) * p[1] * p[3] * sizeof(double);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    RoutePlan plan;
    plan.tokens   = int(p[0]);
    plan.experts  = int(p[1]);
    plan.k        = int(p[2]);
    plan.n        = int(p[3]);
    plan.tiles    = (plan.n + 15) / 16;
    plan.groups   = int(p[4]);

    auto out = static_cast<double*>(output);
    auto partial = static_cast<double*>(workspace);

    int clear_blocks = (plan.tokens * plan.n + 255) / 256;
    clear_result<<<clear_blocks, 256, 0, stream>>>(out, plan.tokens * plan.n);
    if (auto e = hipGetLastError()) return int(e);

    int total_work = plan.experts * plan.tiles;
    int items_per_group = (total_work + plan.groups - 1) / plan.groups;
    int launch_blocks = plan.groups * items_per_group;  // enough to cover all work

    candidate_kernel<<<launch_blocks, 256, 0, stream>>>(
        static_cast<const double*>(x), static_cast<const double*>(y),
        static_cast<const double*>(z), partial, plan);
    if (auto e = hipGetLastError()) return int(e);

    combine_experts<<<launch_blocks, 256, 0, stream>>>(partial, out, plan);
    return int(hipGetLastError());
}
