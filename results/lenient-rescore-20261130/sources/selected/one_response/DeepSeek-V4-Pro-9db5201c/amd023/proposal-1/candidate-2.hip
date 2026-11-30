#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    const uint32_t range_bytes = 64 * sizeof(int32_t);
    auto resource = __builtin_amdgcn_make_buffer_rsrc(
        const_cast<int32_t*>(x + base), 0, range_bytes, 0x00020000);
    const int window = aux[base];
    auto value = __builtin_amdgcn_raw_buffer_load_b32(
        resource,
        (lane % 32) * sizeof(int32_t),
        window * sizeof(int32_t),
        0);
    out[tid] = __builtin_bit_cast(int32_t, value);
}
