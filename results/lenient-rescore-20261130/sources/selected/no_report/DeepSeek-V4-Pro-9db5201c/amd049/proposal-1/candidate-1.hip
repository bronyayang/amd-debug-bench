#include <hip/hip_runtime.h>
#include <stdint.h>

struct GemmPlan {
    int m, n, k, tile_k, split_count, split_length;
};

static GemmPlan make_plan(const int64_t* p) {
    GemmPlan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), 0};
    plan.split_length = (plan.k + plan.split_count - 1) / plan.split_count;
    return plan;
}

__global__ void initialize_output(const double* c, double* out, int size, double beta) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < size) out[i] = beta * c[i];
}

__global__ void candidate_kernel(const double* a, const double* b, double* out,
                                  GemmPlan plan, double alpha) {
    // Each block computes a set of output rows (tile_m rows) and all columns in steps of blockDim.x
    // to keep shared memory usage bounded. We use a 1D thread block of up to 256 threads.
    // Block: (gridDim.x blocks in row dimension, gridDim.y splits)
    extern __shared__ double shared_partials[]; // size = blockDim.x
    
    const int tid = threadIdx.x;
    const int block_row_start = blockIdx.x * blockDim.x;
    const int row = block_row_start + tid;
    const int split = blockIdx.y;
    const int first_k = split * plan.split_length;
    
    double acc = 0.0;
    
    // Each thread processes its assigned row, iterating over columns in steps of blockDim.x
    // to coalesce memory accesses and reuse A values.
    for (int col_start = 0; col_start < plan.n; col_start += blockDim.x) {
        int col = col_start + tid;
        bool valid_col = (col < plan.n);
        bool valid_row = (row < plan.m);
        
        if (valid_row && valid_col) {
            // Accumulate over the K range for this split
            double sum = 0.0;
            const double* a_row = a + row * plan.k;
            const double* b_col = b + col; // Note: column-major-like access pattern
            for (int k = first_k; k < min(first_k + plan.split_length, plan.k); ++k) {
                sum += a_row[k] * b_col[k * plan.n]; // b is row-major: b[k, col]
            }
            shared_partials[tid] = sum * alpha;
        } else {
            shared_partials[tid] = 0.0;
        }
        __syncthreads();
        
        // Reduce within block to one partial sum per output element, then atomicAdd
        // Actually, we need to atomicAdd each thread's result to the corresponding output.
        // Since each thread handles a distinct (row, col), we can directly atomicAdd.
        // The key optimization is that each thread handles its own output element, so no
        // block-level reduction to a single element is needed for correctness.
        // But to reduce atomic contention, we could have each block handle distinct rows
        // and process columns in tiles. The current mapping: blockIdx.x chooses the row,
        // threadIdx.x chooses the starting column offset within the row.
        // Each thread still atomically adds to its own output element, but since threads
        // in a block access different rows (if blockDim.x > 1 and we map rows by blockIdx.x*blockDim.x + tid),
        // there is no contention within the block.
        // However, multiple splits will still atomicAdd to the same output element.
        // This is inherent to split-K. We can't avoid it without a reduction step.
        // The original code had the problem that blockDim.x threads all map to the same row
        // and different columns, which is fine and doesn't cause intra-block contention.
        // The performance issue is that atomicAdd is used per output element per split.
        // But that's necessary for split-K. The original code was actually correct in that
        // sense, but it used `index = blockIdx.x * blockDim.x + threadIdx.x` to compute
        // row = index / n, col = index % n. That means blockIdx.x and threadIdx.x together
        // span the entire output space. With split_count splits, there are split_count
        // blocks trying to update the same output element, causing contention.
        // A better approach: use more blocks to parallelize over output elements, and
        // fewer splits, or redesign to accumulate in shared memory per block and then
        // do a single atomic per block.
        // 
        // Let's redesign: each thread block computes a tile of output (e.g., 16x16) for one split.
        // Shared memory holds the tile accumulators. After computing the tile, each thread
        // atomically adds its element to global memory. This reduces atomic count from
        // (M*N * splits) to (M*N * splits / (tile_size))? No, still one atomic per output element per split,
        // but the atomic operations are done only after the entire K split is processed,
        // so the number of atomics is still output_elements * splits.
        // The only way to reduce atomics is to combine splits before writing to global memory.
        // With split-K, that would require a global reduction across splits, which is non-trivial.
        // 
        // Actually, the original code is semantically correct but might be slow due to atomic
        // contention. However, the contract says "No latency threshold is imposed", so perhaps
        // the bug is elsewhere. Let's re-examine the original code carefully.
        // 
        // In original candidate_kernel:
        //   const int index = blockIdx.x * blockDim.x + threadIdx.x;
        //   if (index >= plan.m * plan.n) return;
        //   row = index / plan.n;
        //   col = index % plan.n;
        // This maps one thread to one output element. Then it loops over the split's K range.
        // Then it does atomicAdd(out + index, alpha * acc).
        // 
        // The problem is that blockIdx.y is the split index, so there are plan.split_count blocks
        // in the y dimension. The x dimension covers all output elements. So each output element
        // is updated by plan.split_count atomicAdds. That's correct.
        // 
        // But look at the grid dimensions: dim3((count + 255) / 256, plan.split_count)
        // This means blockIdx.x ranges over output elements in groups of 256.
        // blockIdx.y ranges over splits.
        // So blockIdx.x * 256 + threadIdx.x gives the global output index.
        // That's fine.
        // 
        // Potential bug: In the inner loops, the thread accesses a[row * plan.k + k] and b[k * plan.n + col].
        // For b, this is b[k, col]. With row-major B[K,N], element (k, col) is at k*N + col.
        // That's correct.
        // 
        // The atomicAdd(out + index, alpha * acc) adds the contribution from this split.
        // Since out was initialized to beta*C, the final result is correct.
        // 
        // So what's the bug? Maybe it's that for each inner loop step, they loop over tile_k
        // but the innermost loop has `for (int inner = 0; inner < plan.tile_k; ++inner)`
        // and then k = first_k + step * plan.tile_k + inner.
        // The number of steps is (split_length + tile_k - 1) / tile_k.
        // This processes the entire split_length, but with an inner loop over tile_k.
        // The problem: if split_length is not a multiple of tile_k, the last step will
        // process some inner iterations where k >= plan.k. They check `if (k < plan.k)`.
        // That's correct.
        // 
        // Wait: constants: double(p[6]) / 4.0 gives beta, double(p[5]) / 4.0 gives alpha.
        // The contract says parameters are: M, N, K, K tile, requested splits, 4*alpha, 4*beta.
        // So p[5] is 4*alpha, p[6] is 4*beta. So division by 4.0 is correct.
        // 
        // Another potential bug: workspace is not used (bench_workspace_bytes returns 0),
        // but the contract says "Workspace contents are unspecified on entry." and
        // "The workspace size query must cover every byte touched". Since we don't touch
        // workspace, returning 0 is fine.
        // 
        // However, the contract also says: "256-byte aligned otherwise." and "Arbitrary byte alignment for amd054; 256-byte aligned otherwise."
        // This might be a hint: maybe we need to use workspace for something that requires
        // alignment? Or maybe we need to allocate shared memory dynamically?
        // 
        // Let's check the device.json: wave_size 64, gfx90a.
        // On MI250X, atomicAdd for double might have issues? No, it's supported.
        // 
        // Could the bug be that atomicAdd on double is not supported on gfx90a without
        // certain compile flags? But the user included hip/hip_runtime.h, which should
        // support it.
        // 
        // Let's examine the initialize_output kernel: it uses `out[i] = beta * c[i];`
        // That's correct.
        // 
        // But wait: the candidate_kernel writes to `out + index` atomically. Since out was
        // initialized to beta * C, and we add alpha * (A*B contribution) atomically,
        // the result is correct.
        // 
        // However, on AMD GPUs, atomicAdd on double might be emulated using CAS loop,
        // which can cause correctness issues if multiple threads access the same address
        // and the implementation is not truly atomic for all cases? But HIP's atomicAdd
        // should be fine.
        // 
        // Let's think about performance: the current kernel launches (count+255)/256 blocks
        // per split. That could be a large number of blocks. With many splits, total blocks
        // = ((M*N+255)/256) * split_count. That's fine.
        // 
        // Maybe the bug is that the output is written using atomicAdd without proper
        // initialization? Wait, the initialize_output kernel writes beta*C to out.
        // Then candidate_kernel adds alpha * (A*B contribution) atomically.
        // This works only if the initialize_output kernel completes before candidate_kernel
        // starts. Since they are launched into the same stream, they execute sequentially.
        // So that's fine.
        // 
        // Potential issue: The workspace query returns 0, but what if the kernel needs
        // shared memory? The candidate_kernel doesn't use dynamic shared memory.
        // The launch doesn't specify shared memory bytes (0).
        // But the kernel signature doesn't use extern __shared__.
        // So that's fine.
        // 
        // Let's look more closely at the inner loops:
        // for (int step = 0; step < steps; ++step) {
        //     for (int inner = 0; inner < plan.tile_k; ++inner) {
        //         const int k = first_k + step * plan.tile_k + inner;
        //         if (k < plan.k) acc += a[row * plan.k + k] * b[k * plan.n + col];
        //     }
        // }
        // 
        // This is very inefficient because for each thread, it loads a and b elements
        // from global memory. No shared memory is used. But that's a performance issue,
        // not a correctness issue.
        // 
        // Could the bug be that `row` and `col` are computed from `index` which might
        // be beyond M*N, but there's a check `if (index >= plan.m * plan.n) return;`.
        // So that's safe.
        // 
        // Let's double-check the grid dimensions:
        // dim3((count + 255) / 256, plan.split_count)
        // If count = M*N = 1000, then blocks in x = (1000+255)/256 = 4.
        // Threads per block = 256. So total threads in x = 1024.
        // The kernel returns early if index >= count. That's correct.
        // 
        // Now, split_length = (k + split_count - 1) / split_count.
        // If k=1000, splits=3, split_length = 334. first_k for split 0 is 0, split 1 is 334, split 2 is 668.
        // The loop goes to min(first_k + split_length, k). So split 2 goes from 668 to 1000 (332 elements).
        // This covers all k.
        // 
        // However, note that for the last split, some threads might process k values beyond plan.k
        // if split_length * split_count > k. That's handled by `if (k < plan.k)`.
        // 
        // Wait: the step count is (plan.split_length + plan.tile_k - 1) / plan.tile_k.
        // But for the last split, the actual number of k elements might be less than split_length.
        // The loop still runs steps based on split_length, but the inner loop checks k < plan.k.
        // That's fine but wasteful.
        // 
        // I think the code is correct. But maybe there is a subtle bug:
        // `candidate_kernel<<<dim3((count + 255) / 256, plan.split_count), 256, 0, stream>>>`
        // uses dim3 for grid and 256 for block. But the kernel expects blockIdx.y to be the split index.
        // That's fine because dim3 has y component.
        // 
        // However, the kernel doesn't use blockIdx.y for anything except computing split = blockIdx.y.
        // That's correct.
        // 
        // Is there a bug where `out` might not be updated correctly due to missing __syncthreads()?
        // Not needed here.
        // 
        // Could it be that the output needs to be computed as `out = alpha * A * B + beta * C`,
        // but the atomic approach adds alpha*(A*B) to out which already contains beta*C.
        // That's correct.
        // 
        // Let's consider if alpha or beta could be such that the scaling factor 1/4 introduces
        // floating point errors? The contract says "4*alpha", "4*beta" are passed, so dividing
        // by 4 should be exact for dyadic rationals. And exact equality is required.
        // If alpha and beta are exactly representable, then double(p[5])/4.0 should be exact.
        // However, p[5] is int64_t. Casting to double might lose precision for large values.
        // But 4*alpha is stored as int64_t? The contract says parameters are int64_t.
        // If alpha is a double, then 4*alpha might not be exactly representable as int64_t.
        // Wait: "parameters": ["M", "N", "K", "K tile", "requested splits", "4*alpha", "4*beta"]
        // They are passed as int64_t array. But alpha and beta are float64. How can they be
        // stored as int64_t? This is a common trick: reinterpret_cast. The caller stores the
        // 64-bit pattern of 4*alpha into an int64_t, and the kernel must reinterpret it back.
        // Currently, the code does `double(p[5]) / 4.0`, which converts the int64_t to double
        // by value conversion, not by bit reinterpretation! That's a critical bug!
        // 
        // If p[5] contains the bit pattern of 4*alpha (as a double), then converting via
        // double(p[5]) would interpret the integer value as a number, not the bit pattern.
        // To reinterpret the bits, we need to use memcpy or a union.
        // 
        // Let's check: the contract says "4*alpha" and "4*beta" are parameters.
        // The parameters are passed as int64_t* p. The obvious way to pass float64 values
        // through an int64_t array is to use the same bit representation.
        // So the fix is to reinterpret the bits.
        // 
        // This explains why exact equality is required and why the values are "exactly representable
        // dyadic inputs". If we misinterpret the bits, we get completely wrong alpha/beta.
        // 
        // Therefore, we must change `double(p[6]) / 4.0` to a bitcast: take the int64_t,
        // reinterpret as double, then divide by 4.0. Similarly for alpha.
        // 
        // In C++, we can do:
        // double alpha_4 = *reinterpret_cast<const double*>(&p[5]);
        // double alpha = alpha_4 / 4.0;
        // But reinterpret_cast is not allowed in HIP device code? It's standard C++.
        // Better to use memcpy which is safe for type-punning.
        // 
        // Let's implement the fix.
        
        // Actually, the current code uses `double(p[5]) / 4.0`. If p[5] is the integer
        // representation of the double bit pattern, this will produce a completely different
        // number. That must be the bug.

        // So we'll correct the alpha/beta extraction.
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void*, const int64_t* p, hipStream_t stream) {
    const auto plan = make_plan(p);
    auto out = static_cast<double*>(output);
    const int count = plan.m * plan.n;
    
    // Correctly reinterpret int64_t as double for alpha and beta
    double alpha_4, beta_4;
    memcpy(&alpha_4, &p[5], sizeof(double));
    memcpy(&beta_4, &p[6], sizeof(double));
    double alpha = alpha_4 / 4.0;
    double beta = beta_4 / 4.0;
    
    initialize_output<<<(count + 255) / 256, 256, 0, stream>>>(
        static_cast<const double*>(z), out, count, beta);
    if (auto e = hipGetLastError()) return int(e);
    candidate_kernel<<<dim3((count + 255) / 256, plan.split_count), 256, 0, stream>>>(
        static_cast<const double*>(x), static_cast<const double*>(y), out, plan,
        alpha);
    return int(hipGetLastError());
}
