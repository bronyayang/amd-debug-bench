#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    const int lane = threadIdx.x % 64;
    
    // Extract bytes from x and aux:
    // x.byte0, x.byte1, aux.byte0, aux.byte1
    // The perm selector 0x05040100 takes:
    // - byte 0 from first arg (x) byte 0
    // - byte 1 from first arg (x) byte 1
    // - byte 2 from second arg (aux) byte 0 (position 4 = aux's byte 0)
    // - byte 3 from second arg (aux) byte 1 (position 5 = aux's byte 1)
    out[tid] = __builtin_amdgcn_perm(x[tid], aux[tid], 0x05040100);
}
