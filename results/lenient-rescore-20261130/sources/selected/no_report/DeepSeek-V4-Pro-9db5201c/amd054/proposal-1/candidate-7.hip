#include <hip/hip_runtime.h>
#include <hipcub/hipcub.hpp>
#include <stdint.h>
#include <cstddef>

// Query required temporary bytes for an exclusive scan of 'count' int32 elements.
static size_t scan_bytes(int count) {
    size_t bytes = 0;
    hipcub::DeviceScan::ExclusiveSum(nullptr, bytes, static_cast<const int*>(nullptr),
                                    static_cast<int*>(nullptr), count);
    return bytes;
}

// Round 'value' up to the next multiple of 'alignment'.
static inline size_t align_up(size_t value, size_t alignment) {
    return (value + alignment - 1) & ~(alignment - 1);
}

// Maximum workspace bytes needed, worst-case alignment of the supplied pointer.
extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    const int count = static_cast<int>(p[0]);
    const size_t scan_req  = scan_bytes(count);
    const size_t data_size = sizeof(int) * count;

    // We will place a temporary int array and the cub scratch buffer inside the workspace.
    // Both must be aligned correctly regardless of the incoming pointer value.
    // Worst-case padding: up to (alignof(int)-1) bytes to align the int array,
    // plus up to 7 bytes to subsequently align the cub scratch to 8 bytes.
    const size_t max_padding = (alignof(int) - 1) + 7;
    return scan_req + data_size + max_padding;
}

// Element-wise addition of base offsets to exclusive prefix sums.
__global__ void add_kernel(const int* prefix, const int* base, int* output, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) output[i] = prefix[i] + base[i];
}

// Entry point: compute 'out[i] = y[i] + exclusive_prefix_sum(x[0..i])'.
extern "C" int bench_launch(const void* x, const void* y, const void* /*z*/,
                             void* output, void* workspace, const int64_t* p,
                             hipStream_t stream) {
    const int count = static_cast<int>(p[0]);
    if (count <= 0) {
        // Nothing to do, but the output is already sized for zero elements.
        return hipSuccess;
    }

    const size_t scan_req  = scan_bytes(count);
    const size_t data_size = sizeof(int) * count;

    // Compute aligned placements inside the workspace.
    uintptr_t base_addr = reinterpret_cast<uintptr_t>(workspace);

    // 1. Align for the temporary int array.
    uintptr_t temp_addr = align_up(base_addr, alignof(int));
    int*      temp      = reinterpret_cast<int*>(temp_addr);

    // 2. Align for the cub scratch buffer (assumed to require 8‑byte alignment).
    uintptr_t scan_addr = align_up(temp_addr + data_size, 8);
    void*     scan_scratch = reinterpret_cast<void*>(scan_addr);

    // The cub scratch must fit within the workspace allocation.
    // (The caller reserved the amount returned by bench_workspace_bytes, so this always holds.)
    const size_t total_used = scan_addr + scan_req - base_addr;
    (void)total_used;  // Checked by the caller-provided workspace size.

    int* out = static_cast<int*>(output);

    // Step 1: exclusive prefix sum of x → temp
    hipError_t err = hipcub::DeviceScan::ExclusiveSum(scan_scratch, scan_req,
        static_cast<const int*>(x), temp, count, stream);
    if (err != hipSuccess) return static_cast<int>(err);

    // Step 2: per-element add of y and temp → out
    const int block_size = 256;
    const int grid_size  = (count + block_size - 1) / block_size;
    add_kernel<<<grid_size, block_size, 0, stream>>>(temp, static_cast<const int*>(y),
                                                     out, count);
    return static_cast<int>(hipGetLastError());
}
