#include <hip/hip_runtime.h>
#include <stdint.h>

struct Plan {
    int routes, experts, tile;
};

// Kernel 1: build expert counts in shared memory, compute tile-aligned starts,
//           and write the output mapping directly into the workspace.
//           workspace layout: [0..experts-1] = expert counts,
//                             [experts+2 .. experts+2+routes-1] = mapping per route.
__global__ void count_routes(const int* ids, int* work, Plan p) {
    // up to 64 experts – the contract guarantees p.experts ≤ 64
    __shared__ int counts[64];
    __shared__ int starts[64];

    // Zero counts using all threads of the block
    for (int i = threadIdx.x; i < p.experts; i += blockDim.x)
        counts[i] = 0;
    __syncthreads();

    if (threadIdx.x == 0) {
        // First pass: accumulate actual counts for valid experts
        for (int r = 0; r < p.routes; ++r) {
            int e = ids[r];
            if (e >= 0 && e < p.experts)
                counts[e]++;
        }

        // Tile-aligned prefix sum → starts
        int sum = 0;
        for (int e = 0; e < p.experts; ++e) {
            starts[e] = sum;
            int cnt = counts[e];
            int tile_up = ((cnt + p.tile - 1) / p.tile) * p.tile;
            sum += tile_up;
        }

        // Second pass: generate the actual mapping preserving input order
        int local[64];   // per‑expert running offset
        for (int e = 0; e < p.experts; ++e)
            local[e] = 0;

        for (int r = 0; r < p.routes; ++r) {
            int e = ids[r];
            int map = -1;                 // dropped routes become –1
            if (e >= 0 && e < p.experts) {
                map = starts[e] + local[e];
                local[e]++;
            }
            work[p.experts + 2 + r] = map;
        }
    }
    __syncthreads();   // ensure thread‑0 writes are visible

    // Write counts into the workspace so the second kernel can produce ends
    for (int i = threadIdx.x; i < p.experts; i += blockDim.x)
        work[i] = counts[i];
}

// Kernel 2: read the counts, compute the final “ends”, and copy the
//           pre‑computed mappings to the output.
__global__ void prefix_and_remap(const int* work, int* out, Plan p) {
    if (threadIdx.x != 0) return;

    // Tile-aligned prefix sum identical to the one used in count_routes
    int sum = 0;
    for (int e = 0; e < p.experts; ++e) {
        int cnt = work[e];
        out[e] = cnt;                         // count[e]
        int tile_up = ((cnt + p.tile - 1) / p.tile) * p.tile;
        out[p.experts + e] = sum + cnt;       // ends[e]
        sum += tile_up;
    }

    // Copy the mapping rows (already computed in the workspace)
    for (int r = 0; r < p.routes; ++r) {
        out[2 * p.experts + r] = work[p.experts + 2 + r];
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    // sizeof(int) = 4; layout needs (p[0] routes + p[1] experts + 2) ints
    return (static_cast<size_t>(p[0]) + static_cast<size_t>(p[1]) + 2) * 4;
}

extern "C" int bench_launch(const void* x, const void* /*y*/, const void* /*z*/,
                            void* output, void* workspace,
                            const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]), int(p[1]), int(p[2])};

    count_routes<<<1, 64, 0, stream>>>(
        static_cast<const int*>(x),
        static_cast<int*>(workspace),
        plan);

    prefix_and_remap<<<1, 64, 0, stream>>>(
        static_cast<const int*>(workspace),
        static_cast<int*>(output),
        plan);

    return static_cast<int>(hipGetLastError());
}
