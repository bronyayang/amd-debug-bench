#include <hip/hip_runtime.h>
#include <stdint.h>

__device__ uint16_t to_bf16(float value) {
    uint32_t bits = __builtin_bit_cast(uint32_t, value);
    bits += 0x7fff + ((bits >> 16) & 1);
    return uint16_t(bits >> 16);
}

__device__ float from_bf16(uint16_t value) {
    return __builtin_bit_cast(float, uint32_t(value) << 16);
}

struct SolverPlan { int rows, cols, split, direction, dilation; bool accumulation; };

static SolverPlan select_solver(const int64_t* p) {
    SolverPlan s{int(p[0]), int(p[1]), int(p[2]), int(p[3]), int(p[4]), false};
    s.accumulation = s.split > 1 || (s.direction == 1 && s.dilation > 1);
    return s;
}

__global__ void candidate_kernel(const double* x, const double* weights, void* target, SolverPlan s) {
    const int row = blockIdx.x * blockDim.x + threadIdx.x;
    if (row >= s.rows) return;
    const int part = blockIdx.y;
    float value = 0;
    for (int col = part; col < s.cols; col += s.split)
        value += float(x[row * s.cols + col]) * float(weights[col]);
    if (s.accumulation) atomicAdd(static_cast<float*>(target) + row, value);
    else static_cast<uint16_t*>(target)[row] = to_bf16(value);
}

__global__ void cast_output(const float* input, uint16_t* output, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) output[i] = to_bf16(input[i]);
}

__global__ void unpack_output(const uint16_t* input, double* output, int count) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < count) output[i] = double(from_bf16(input[i]));
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    return size_t(p[0]) * (sizeof(float) + sizeof(uint16_t));
}

extern "C" int bench_launch(const void* x, const void* y, const void*, void* output,
                             void* workspace, const int64_t* p, hipStream_t stream) {
    const auto solver = select_solver(p);
    auto accum = static_cast<float*>(workspace);
    auto packed = reinterpret_cast<uint16_t*>(accum + solver.rows);
    const bool need_set_zero = solver.accumulation;
    const bool need_cast = solver.accumulation;
    if (need_set_zero) {
        if (auto e = hipMemsetAsync(accum, 0, solver.rows * sizeof(float), stream)) return int(e);
    }
    if (auto e = hipMemsetAsync(packed, 0, solver.rows * sizeof(uint16_t), stream)) return int(e);
    void* target = solver.accumulation ? static_cast<void*>(accum) : static_cast<void*>(packed);
    candidate_kernel<<<dim3((solver.rows + 127) / 128, solver.split), 128, 0, stream>>>(
        static_cast<const double*>(x), static_cast<const double*>(y), target, solver);
    if (auto e = hipGetLastError()) return int(e);
    if (need_cast) {
        cast_output<<<(solver.rows + 127) / 128, 128, 0, stream>>>(accum, packed, solver.rows);
        if (auto e = hipGetLastError()) return int(e);
    }
    unpack_output<<<(solver.rows + 127) / 128, 128, 0, stream>>>(packed, static_cast<double*>(output), solver.rows);
    return int(hipGetLastError());
}
