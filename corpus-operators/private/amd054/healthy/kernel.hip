#include <hip/hip_runtime.h>
#include <hipcub/hipcub.hpp>
#include <stdint.h>

struct Storage { void* pointer; size_t bytes; };

static Storage scan_storage(void* raw, size_t required) {
    const uintptr_t address = reinterpret_cast<uintptr_t>(raw);
    return {reinterpret_cast<void*>((address + 255) & ~uintptr_t(255)), required + 255};
}

static size_t scan_bytes(int count) {
    size_t bytes = 0;
    hipcub::DeviceScan::ExclusiveSum(nullptr, bytes, static_cast<const int*>(nullptr),
                                    static_cast<int*>(nullptr), count);
    return bytes;
}

__global__ void candidate_kernel(const int* prefix, const int* base, int* output, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) output[i] = prefix[i] + base[i];
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    return scan_storage(nullptr, scan_bytes(int(p[0]))).bytes;
}

extern "C" int bench_launch(const void* x, const void* y, const void*, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    const int count = p[0];
    const auto storage = scan_storage(workspace, scan_bytes(count));
    size_t bytes = scan_bytes(count);
    auto out = static_cast<int*>(output);
    if (auto e = hipcub::DeviceScan::ExclusiveSum(storage.pointer, bytes,
            static_cast<const int*>(x), out, count, stream)) return int(e);
    candidate_kernel<<<(count + 255) / 256, 256, 0, stream>>>(out, static_cast<const int*>(y), out, count);
    return int(hipGetLastError());
}
