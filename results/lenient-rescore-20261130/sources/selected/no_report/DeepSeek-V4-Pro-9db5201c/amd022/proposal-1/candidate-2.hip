#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int row = blockIdx.x;
    const int col = aux[tid];                  // lane parameter for this thread

    // Resource covering the whole x tensor of shape [n, 64]
    const uint32_t range_bytes = n * 64 * sizeof(int32_t);
    auto resource = __builtin_amdgcn_make_buffer_rsrc(
        const_cast<int32_t*>(x), 0, range_bytes, 0x00020000);

    // Byte offset of element x[row * 64 + col]
    const unsigned offset = (row * 64 + col) * sizeof(int32_t);
    auto value = __builtin_amdgcn_raw_buffer_load_b32(resource, offset, 0, 0);

    out[tid] = __builtin_bit_cast(int32_t, value);
}
