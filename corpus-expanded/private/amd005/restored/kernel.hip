#include <hip/hip_runtime.h>
#include <stdint.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x;
    const int base = blockIdx.x * 64;
    const int width = aux[0];
    const int group_base = (lane / width) * width;
    const uint64_t votes = __ballot(x[tid] > 0);
    const uint64_t mask = width == 64 ? ~0ull : ((1ull << width) - 1);
    const uint64_t selected = (votes >> group_base) & mask;
    out[tid] = __popcll(selected);
}
