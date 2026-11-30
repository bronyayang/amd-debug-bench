#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>
__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int row = blockIdx.x;
    const int lane = threadIdx.x;
    const int tid = row * 64 + lane;
    if (tid >= n) return;
    // output bytes: x.byte0, x.byte1, aux.byte0, aux.byte1
    // x is first arg (bytes 0-3), aux is second arg (bytes 4-7)
    // selector: byte0=0, byte1=1, byte2=4, byte3=5 -> 0x05040100
    out[tid] = __builtin_amdgcn_perm(x[tid], aux[tid], 0x05040100);
}
