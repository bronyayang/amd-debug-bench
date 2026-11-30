#include <hip/hip_runtime.h>
#include <hipcub/hipcub.hpp>
#include <stdint.h>

static size_t scan_bytes(int count) {
    size_t bytes = 0;
    hipcub::DeviceScan::ExclusiveSum(nullptr, bytes, static_cast<const int*>(nullptr),
                                    static_cast<int*>(nullptr), count);
    return bytes;
}

__global__ void fused_kernel(const int* x, const int* y, int* out, int count) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) {
        // This will be overwritten by scan, so just add y
        out[i] = y[i];
    }
}

__global__ void add_base_kernel(const int* y, int* out, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) {
        out[i] = out[i] + y[i];
    }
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
    
    // Compute exclusive sum of x into output using provided workspace
    hipError_t err = hipcub::DeviceScan::ExclusiveSum(workspace, bytes, x_data, out, count, stream);
    if (err != hipSuccess) {
        return int(err);
    }
    
    // Add base offsets: out[i] = out[i] + y[i]
    hipLaunchKernelGGL(add_base_kernel, dim3((count + 255) / 256), dim3(256), 0, stream, 
                       y_data, out, count);
    
    return int(hipGetLastError());
}
