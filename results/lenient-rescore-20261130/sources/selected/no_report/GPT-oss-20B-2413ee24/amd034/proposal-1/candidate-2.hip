#include <hip/hip_runtime.h>
#include <stdint.h>
#include <limits.h>

__global__ void candidate_kernel(const int32_t* x, const int32_t* aux,
                                 int32_t* out, int n) {
    // Compute the global index for the current thread.
    const int idx = blockIdx.x * blockDim.x + threadIdx.x;

    // Each row has 64 elements; ensure we don't access outside the logical tensor.
    if (idx >= n * 64) return;

    // Load the input words.
    const int32_t xv = x[idx];
    const int32_t av = aux[idx];

    // Extract the required bytes.
    const uint8_t xb0 = static_cast<uint8_t>(xv & 0xFFu);
    const uint8_t xb1 = static_cast<uint8_t>((xv >> 8) & 0xFFu);
    const uint8_t ab0 = static_cast<uint8_t>(av & 0xFFu);
    const uint8_t ab1 = static_cast<uint8_t>((av >> 8) & 0xFFu);

    // Pack the bytes into the output word: [x.byte0, x.byte1, aux.byte0, aux.byte1].
    out[idx] = static_cast<int32_t>((ab1 << 24) | (ab0 << 16) | (xb1 << 8) | xb0);
}
