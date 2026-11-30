#include <hip/hip_runtime.h>
#include <stdint.h>

struct MatrixView {
    const double* data;
    int rows, cols;
    bool transposed;
    __device__ double at(int row, int col) const {
        return data[transposed ? col * rows + row : row * cols + col];
    }
};

__device__ double dot(MatrixView a, MatrixView b, int row, int col, int k) {
    double acc = 0;
    for (int q = 0; q < k; ++q) acc += a.at(row, q) * b.at(q, col);
    return acc;
}

__device__ double2 finish_pair(double2 acc, double2 old, double alpha, double beta) {
    acc.x *= alpha;
    acc.x += beta * old.x;
    acc.y *= alpha;          // Fix: apply alpha to y‑component as well
    acc.y += beta * old.y;
    return acc;
}

template <bool Packed>
__global__ void candidate_kernel(MatrixView a, MatrixView b, const double* c, double* out,
                                  int m, int n, int k, double alpha, double beta) {
    const int tid = blockIdx.x * blockDim.x + threadIdx.x;
    if constexpr (Packed) {
        const int pairs_per_row = n / 2;
        if (tid >= m * pairs_per_row) return;
        const int row = tid / pairs_per_row;
        const int col = 2 * (tid % pairs_per_row);
        double2 acc{dot(a, b, row, col, k), dot(a, b, row, col + 1, k)};
        const double2 old = reinterpret_cast<const double2*>(c + row * n)[col / 2];
        reinterpret_cast<double2*>(out + row * n)[col / 2] = finish_pair(acc, old, alpha, beta);
    } else {
        if (tid >= m * n) return;
        const int row = tid / n, col = tid % n;
        out[tid] = alpha * dot(a, b, row, col, k) + beta * c[tid];
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                             void*, const int64_t* p, hipStream_t stream) {
    const int m = p[0], n = p[1], k = p[2];
    MatrixView a{static_cast<const double*>(x), m, k, bool(p[3])};
    MatrixView b{static_cast<const double*>(y), k, n, bool(p[4])};
    auto c = static_cast<const double*>(z);
    auto out = static_cast<double*>(output);
    const double alpha = double(p[5]) / 4.0, beta = double(p[6]) / 4.0;
    const bool packed = n % 2 == 0 && p[7];
    if (packed)
        candidate_kernel<true><<<(m * n / 2 + 255) / 256, 256, 0, stream>>>(a, b, c, out, m, n, k, alpha, beta);
    else
        candidate_kernel<false><<<(m * n + 255) / 256, 256, 0, stream>>>(a, b, c, out, m, n, k, alpha, beta);
    return int(hipGetLastError());
}
