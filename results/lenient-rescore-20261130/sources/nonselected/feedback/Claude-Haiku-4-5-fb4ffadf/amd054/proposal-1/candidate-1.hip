#include <hip/hip_runtime.h>
#include <hipcub/hipcub.hpp>
#include <stdint.h>

static size_t scan_bytes(int count) {
    size_t bytes = 0;
    hipcub::DeviceScan::ExclusiveSum(nullptr, bytes, static_cast<const int*>(nullptr),
                                    static_cast<int*>(nullptr), count);
    return bytes;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    return scan_bytes(int(p[0]));
}

extern "C" int bench_launch(const void* x, const void* y, const void*, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    const int count = int(p[0]);
    const int* x_data = static_cast<const int*>(x);
    const int* y_data = static_cast<const int*>(y);
    int* out = static_cast<int*>(output);
    
    size_t bytes = scan_bytes(count);
    
    // Compute exclusive sum of x into output
    if (auto e = hipcub::DeviceScan::ExclusiveSum(workspace, bytes, x_data, out, count, stream)) {
        return int(e);
    }
    
    // Add base offsets: out[i] += y[i]
    const int block_size = 256;
    const int grid_size = (count + block_size - 1) / block_size;
    
    auto add_kernel = [=] __global__ () {
        const int i = blockIdx.x * blockDim.x + threadIdx.x;
        if (i < count) {
            out[i] = out[i] + y_data[i];
        }
    };
    
    // Use a simple kernel to add y to the scan result
    hipLaunchKernelGGL([=] __global__ () {
        const int i = blockIdx.x * blockDim.x + threadIdx.x;
        if (i < count) {
            out[i] = out[i] + y_data[i];
        }
    }, dim3(grid_size), dim3(block_size), 0, stream);
    
    return int(hipGetLastError());
}
