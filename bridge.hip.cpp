// Fixed launch bridge. Candidate packages contain only kernel.hip.
#include <hip/hip_runtime.h>
#include <stdint.h>
#include "kernel.hip"
#ifndef BENCH_ROW_WIDTH
#define BENCH_ROW_WIDTH 64
#endif

extern "C" int bench_launch(const int32_t* x, const int32_t* aux,
                            int32_t* out, int n, void* stream) {
    if (n <= 0 || n % BENCH_ROW_WIDTH) return static_cast<int>(hipErrorInvalidValue);
    hipLaunchKernelGGL(candidate_kernel, dim3(n / BENCH_ROW_WIDTH), dim3(BENCH_ROW_WIDTH), 0,
                       reinterpret_cast<hipStream_t>(stream), x, aux, out, n);
    return static_cast<int>(hipGetLastError());
}

extern "C" int bench_wave_size() {
    hipDeviceProp_t prop;
    int device;
    if (hipGetDevice(&device) != hipSuccess) return -1;
    if (hipGetDeviceProperties(&prop, device) != hipSuccess) return -1;
    return prop.warpSize;
}
