#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

__device__ float round_bf16(float value) {
    // Convert float32 to bfloat16 with round-to-nearest-even (RNE)
    uint32_t bits = __builtin_bit_cast(uint32_t, value);
    
    // For NaN/Inf, just truncate mantissa to BF16 width
    if ((bits & 0x7F800000U) == 0x7F800000U) {
        return __builtin_bit_cast(float, bits & 0xFFFF0000U);
    }
    
    // Lower 16 bits are truncated. Round up if > halfway, or exactly halfway and
    // the BF16 LSB (bit 16) is set (tie to even).
    uint32_t trunc_bits = bits & 0xFFFFU;
    bool round_up = (trunc_bits > 0x8000U) ||
                    (trunc_bits == 0x8000U && (bits & 0x10000U));
    
    uint32_t result = bits & 0xFFFF0000U;
    if (round_up) {
        result += 0x10000U;  // Add 1 to the BF16 LSB position
    }
    return __builtin_bit_cast(float, result);
}

__global__ void inverse_rms(const double* x, double* inv, int rows, int cols, double epsilon) {
    int r = blockIdx.x * blockDim.x + threadIdx.x;
    if (r >= rows) return;
    double sum = 0.0;
    for (int j = 0; j < cols; ++j) {
        double v = x[r * cols + j];
        sum += v * v;
    }
    inv[r] = 1.0 / sqrt(sum / cols + epsilon);
}

__global__ void apply(const double* x, const double* gamma, const double* inv,
                      double* out, int rows, int cols) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    int total = rows * cols;
    if (idx >= total) return;

    int r = idx / cols;
    int c = idx % cols;

    // 1) FP64 x * FP64 inv -> FP32
    float norm_val = float(x[idx] * inv[r]);
    // 2) Convert to BF16 (RNE), then expand back to FP32
    float bf16_norm = round_bf16(norm_val);
    // 3) Multiply by FP32 gamma, keep full FP32 product
    float product = bf16_norm * float(gamma[c]);
    // 4) Widen to FP64 — no further BF16 rounding
    out[idx] = double(product);
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    // Workspace holds one double per row for inverse RMS values
    return size_t(p[0]) * sizeof(double);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z,
                            void* output, void* workspace, const int64_t* p,
                            hipStream_t stream) {
    int rows = static_cast<int>(p[0]);
    int cols = static_cast<int>(p[1]);
    double epsilon = static_cast<double>(p[2]) / 65536.0;

    inverse_rms<<<(rows + 63) / 64, 64, 0, stream>>>(
        (const double*)x, (double*)workspace, rows, cols, epsilon);

    int total_elems = rows * cols;
    apply<<<(total_elems + 127) / 128, 128, 0, stream>>>(
        (const double*)x, (const double*)y, (const double*)workspace,
        (double*)output, rows, cols);

    return int(hipGetLastError());
}
