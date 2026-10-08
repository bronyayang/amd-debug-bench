#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    const int wave = threadIdx.x / 64;
    const int base = blockIdx.x * 64;
    out[tid] = 0;
    const uint32_t range_bytes = 64 * sizeof(int32_t);
    auto resource = __builtin_amdgcn_make_buffer_rsrc(out + base, 0, range_bytes, 0x00020000);
    if (aux[tid] > 0)
        __builtin_amdgcn_raw_buffer_store_b32(__builtin_bit_cast(uint32_t, x[tid]), resource, lane * 4, 0, 0);
}
