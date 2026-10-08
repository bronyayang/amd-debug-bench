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
    using int2 = int32_t __attribute__((ext_vector_type(2)));
    auto raw = __builtin_amdgcn_raw_buffer_load_b64(resource, (lane / 2) * 4, 0, 0);
    const int2 pair = __builtin_bit_cast(int2, raw);
    out[tid] = pair[lane % 2];
}
