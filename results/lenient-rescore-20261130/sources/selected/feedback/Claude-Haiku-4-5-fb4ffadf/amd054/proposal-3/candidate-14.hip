#include <hip/hip_runtime.h>
#include <hipcub/hipcub.hpp>
#include <stdint.h>

__global__ void add_base_kernel(const int* y, int* out, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) {
        out[i] = out[i] + y[i];
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    int count = int(p[0]);
    size_t bytes = 0;
    hipcub::DeviceScan::ExclusiveSum(nullptr, bytes, static_cast<const int*>(nullptr),
                                    static_cast<int*>(nullptr), count);
    return bytes;
}

extern "C" int bench_launch(const void* x, const void* y, const void*, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    int count = int(p[0]);
    const int* x_data = static_cast<const int*>(x);
    const int* y_data = static_cast<const int*>(y);
    int* out = static_cast<int*>(output);
    
    // Let hipcub determine the temp_storage_bytes it needs
    size_t temp_storage_bytes = 0;
    hipcub::DeviceScan::ExclusiveSum(nullptr, temp_storage_bytes, x_data, out, count);
    
    // Now call with actual workspace
    hipError_t err = hipcub::DeviceScan::ExclusiveSum(workspace, temp_storage_bytes,
                                                      x_data, out, count, stream);
    if (err != hipSuccess) {
        return int(err);
    }
    
    // Add base offsets
    hipLaunchKernelGGL(add_base_kernel, dim3((count + 255) / 256), dim3(256), 0, stream,
                       y_data, out, count);
    
    return int(hipGetLastError());
}
