#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan {
    int rows, cols, stride, kind, pitch;
    float epsilon;

    Plan(const int64_t* p)
        : rows(p[0]), cols(p[1]), stride(p[2]), kind(p[3]),
          pitch((cols + 31) / 32 * 32), epsilon(p[4] * 0.000001f) {}
};

__device__ float decode(uint16_t x, int kind) {
    if (kind)
        return __builtin_bit_cast(float, uint32_t(x) << 16);
    return float(__builtin_bit_cast(_Float16, x));
}

__device__ float wave_sum(float x) {
    for (int d = 32; d; d /= 2)
        x += __shfl_xor(x, d, 64);
    return x;
}

__device__ float wave_max(float x) {
    for (int d = 32; d; d /= 2) {
        float other = __shfl_xor(x, d, 64);
        x = fmaxf(x, other);
    }
    return x;
}

__device__ float block_sum(float x, float* work) {
    int lane = threadIdx.x % 64;
    int wave = threadIdx.x / 64;

    x = wave_sum(x);
    if (lane == 0)
        work[wave] = x;
    __syncthreads();

    x = lane < 4 ? work[lane] : 0.0f;
    x = wave_sum(x);
    __syncthreads();
    return x;
}

__device__ float block_max(float x, float* work) {
    int lane = threadIdx.x % 64;
    int wave = threadIdx.x / 64;

    x = wave_max(x);
    if (lane == 0)
        work[wave] = x;
    __syncthreads();

    x = lane < 4 ? work[lane] : 0.0f;
    x = wave_max(x);
    __syncthreads();
    return x;
}

__global__ void statistics(const uint16_t* x, const uint16_t* residual,
                           float* stats, Plan p) {
    __shared__ float work[4];
    __shared__ float shared_mean;

    int row = blockIdx.x;
    float sum = 0.0f;

    for (int col = threadIdx.x; col < p.cols; col += 256) {
        int offset = row * p.stride + col;
        sum += decode(x[offset], p.kind) +
               decode(residual[offset], p.kind);
    }

    sum = block_sum(sum, work);
    if (threadIdx.x == 0)
        shared_mean = sum / float(p.cols);
    __syncthreads();

    float mean = shared_mean;
    float squares = 0.0f;
    for (int col = threadIdx.x; col < p.cols; col += 256) {
        int offset = row * p.stride + col;
        float value = decode(x[offset], p.kind) +
                      decode(residual[offset], p.kind);
        float delta = value - mean;
        squares += delta * delta;
    }

    squares = block_sum(squares, work);
    if (threadIdx.x == 0) {
        float variance = squares / float(p.cols);
        stats[row * 2] = mean;
        stats[row * 2 + 1] = 1.0f / sqrtf(variance + p.epsilon);
    }
}

__global__ void normalize(const uint16_t* x, const uint16_t* residual,
                          const float* affine, const float* stats,
                          _Float16* work, Plan p) {
    int row = blockIdx.x;
    float mean = stats[row * 2];
    float inv = stats[row * 2 + 1];

    for (int col = threadIdx.x; col < p.cols; col += 256) {
        int input_offset = row * p.stride + col;
        float value = decode(x[input_offset], p.kind) +
                      decode(residual[input_offset], p.kind);
        value = (value - mean) * inv * affine[col] + affine[p.cols + col];
        work[row * p.pitch + col] = _Float16(value);
    }
}

__global__ void quantize(const _Float16* work, int8_t* quant,
                         float* scales, _Float16* norm, Plan p) {
    __shared__ float shared[4];

    int row = blockIdx.x;
    float peak = 0.0f;
    for (int col = threadIdx.x; col < p.cols; col += 256) {
        peak = fmaxf(peak, fabsf(float(work[row * p.pitch + col])));
    }

    peak = block_max(peak, shared);
    float scale = peak > 0.0f ? peak / 127.0f : 1.0f;
    if (threadIdx.x == 0)
        scales[row] = scale;

    for (int col = threadIdx.x; col < p.cols; col += 256) {
        _Float16 value = work[row * p.pitch + col];
        int output_offset = row * p.cols + col;
        norm[output_offset] = value;

        float q = nearbyintf(float(value) / scale);
        q = fmaxf(-127.0f, fminf(127.0f, q));
        quant[output_offset] = int8_t(q);
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* v) {
    Plan p(v);
    size_t stats_region =
        (size_t(p.rows) * 8 + 255) & ~size_t(255);
    return stats_region + size_t(p.rows) * p.pitch * 2;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z,
                            void* out, void* raw, const int64_t* v,
                            hipStream_t stream) {
    Plan p(v);

    size_t stats_region =
        (size_t(p.rows) * 8 + 255) & ~size_t(255);
    float* stats = static_cast<float*>(raw);
    _Float16* work =
        reinterpret_cast<_Float16*>(static_cast<char*>(raw) + stats_region);

    size_t scale_offset =
        (size_t(p.rows) * p.cols + 3) & ~size_t(3);
    float* scales =
        reinterpret_cast<float*>(static_cast<char*>(out
