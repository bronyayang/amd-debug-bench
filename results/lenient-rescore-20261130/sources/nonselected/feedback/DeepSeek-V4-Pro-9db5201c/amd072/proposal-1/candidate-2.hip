#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int tokens,experts,topk,width; };

__global__ void sort_routes(const double* routes,int* reverse,int* sorted,Plan p) {
    if(threadIdx.x) return;
    int count = p.tokens * p.topk;
    // Initialise all entries to -1 so that missing routes are safely ignored
    for (int i = 0; i < count; ++i) {
        reverse[i] = -1;
        sorted[i]  = -1;
    }
    int slot = 0;
    for (int e = 0; e < p.experts; ++e)
        for (int i = 0; i < count; ++i)
            if (int(routes[i]) == e && routes[count + i] != 0) {
                reverse[i] = slot;
                sorted[slot++] = i;
            }
}

__global__ void expert_stage(const double* x, const double* weights, const double* routes,
                             const int* sorted, double* projected, Plan p) {
    int count = p.tokens * p.topk;
    int index = blockIdx.x * blockDim.x + threadIdx.x;
    if (index >= count * p.width) return;
    int slot = index / p.width;
    int d    = index % p.width;
    int route = sorted[slot];
    if (route < 0) {
        projected[index] = 0.0;
        return;
    }
    int token = route / p.topk;
    int expert = int(routes[route]);
    double w   = routes[count + route];
    projected[index] = x[token * p.width + d] * weights[expert * p.width + d] * w;
}

__global__ void scatter(const int* reverse, const double* projected, double* out, Plan p) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= p.tokens * p.width) return;
    int t = i / p.width;
    int d = i % p.width;
    double sum = 0.0;
    for (int j = 0; j < p.topk; ++j) {
        int slot = reverse[t * p.topk + j];
        if (slot >= 0)
            sum += projected[slot * p.width + d];
    }
    out[i] = sum;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    // workspace holds: reverse (int), sorted (int), projected (double)
    // count = tokens * topK
    // size = count * (sizeof(int) + sizeof(int) + width * sizeof(double))
    int64_t tokens = p[0], topk = p[2], width = p[3];
    return (size_t)(tokens * topk * (2 * sizeof(int) + width * sizeof(double)));
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3])};
    int count = plan.tokens * plan.topk;

    int*    reverse    = (int*)workspace;
    int*    sorted     = reverse + count;
    double* projected  = (double*)(sorted + count);

    sort_routes<<<1, 64, 0, stream>>>((const double*)z, reverse, sorted, plan);
    expert_stage<<<(count * plan.width + 127) / 128, 128, 0, stream>>>(
        (const double*)x, (const double*)y, (const double*)z, sorted, projected, plan);
    scatter<<<(plan.tokens * plan.width + 127) / 128, 128, 0, stream>>>(
        reverse, projected, (double*)output, plan);

    return int(hipGetLastError());
}
