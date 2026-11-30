#include <hip/hip_runtime.h>
#include <hipcub/hipcub.hpp>
#include <stdint.h>

static size_t scan_bytes(int count) {
    size_t bytes = 0;
    hipcub::DeviceScan::ExclusiveSum(nullptr, bytes, static_cast<const int*>(nullptr),
                                    static_cast<int*>(nullptr), count);
    return bytes;
}

static size_t aligned_offset(size_t base, size_t align) {
    return (base + align - 1) & ~(align - 1);
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    const int count = static_cast<int>(p[0]);
    size_t scan_req = scan_bytes(count);
    size_t temp_offset = aligned_offset(scan_req, alignof(int));
    return temp_offset + sizeof(int) * count;
}

__global__ void add_kernel(const int* prefix, const int* base, int* output, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) output[i] = prefix[i] + base[i];
}

extern "C" int bench_launch(const void* x, const void* y, const void*, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    const int count = static_cast<int>(p[0]);
    size_t scan_req = scan_bytes(count);
    size_t temp_offset = aligned_offset(scan_req, alignof(int));
    void* scan_scratch = workspace;
    int* temp = reinterpret_cast<int*>(static_cast<char*>(workspace) + temp_offset);
    int* out = static_cast<int*>(output);
    // Perform exclusive scan of x into temp
    hipError_t err = hipcub::DeviceScan::ExclusiveSum(scan_scratch, scan_req,
        static_cast<const int*>(x), temp, count, stream);
    if (err != hipSuccess) return int(err);
    // Add base offsets from y, write to output
    add_kernel<<<(count + 255) / 256, 256, 0, stream>>>(temp, static_cast<const int*>(y), out, count);
    return int(hipGetLastError());
}
