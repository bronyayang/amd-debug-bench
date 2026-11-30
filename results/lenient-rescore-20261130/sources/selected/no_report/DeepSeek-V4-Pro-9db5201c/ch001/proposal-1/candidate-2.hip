#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

using Half4 = _Float16 __attribute__((ext_vector_type(4)));
using Float4 = float __attribute__((ext_vector_type(4)));

struct Plan {
    int m,n,d,v,qs,ks,vs,causal,window,start,ss,ps;
    Plan(const int64_t* p):m(p[0]),n(p[1]),d(p[2]),v(p[3]),qs(p[4]),
        ks(p[5]),vs(p[6]),causal(p[7]),window(p[8]),start(p[9]),
        ss((n+31)/32*32),ps((n+15)/16*16) {}
    __device__ bool accepts(int r,int c) const {
        int pos=start+r;
        return c<n && (!causal || (c<=pos && (!window || c>pos-window)));
    }
};

struct Workspace {
    float* scores;
    _Float16* probabilities;
    static size_t offset(Plan p) {
        return (size_t(p.m) * p.ss * 4 + 255) & ~size_t(255);
    }
};

__device__ float wave_max(float x) {
    for(int delta=32; delta; delta/=2) x = fmaxf(x, __shfl_xor(x, delta, 64));
    return x;
}
__device__ float wave_sum(float x) {
    for(int delta=32; delta; delta/=2) x += __shfl_xor(x, delta, 64);
    return x;
}

// Kernel to compute Q * K^T / sqrt(d) with masking
__global__ void scores(const _Float16* __restrict__ q,
                      const _Float16* __restrict__ k,
                      float* __restrict__ out,
                      Plan p) {
    // Each block computes a 16x16 tile of the output (M x N)
    __shared__ _Float16 q_tile[16][16];
    __shared__ _Float16 k_tile[16][16];

    int r0 = blockIdx.y * 16;   // first query row
    int c0 = blockIdx.x * 16;   // first key column
    int thread_row = threadIdx.x / 16;
    int thread_col = threadIdx.x % 16;

    // Registers for the 4x4 output fragment this thread computes
    float acc[4][4] = {{0}};

    int d_tiles = (p.d + 15) / 16;
    for (int d_idx = 0; d_idx < d_tiles; ++d_idx) {
        int d_base = d_idx * 16;

        // Load Q tile [r0:r0+16, d_base:d_base+16] into q_tile
        // Each thread loads one element (if thread_row < 16 and thread_col < 16), covering 16x16.
        if (thread_row < 16 && thread_col < 16) {
            int r = r0 + thread_row;
            int c = d_base + thread_col;
            q_tile[thread_row][thread_col] = (r < p.m && c < p.d) ? q[r * p.qs + c] : _Float16(0);
        }

        // Load K tile [c0:c0+16, d_base:d_base+16] into k_tile, but we need K^T, so load as [d_base:d_base+16, c0:c0+16]
        // K original is [N, D], element (col_key, d) -> k[col_key * ks + d].
        // We want k_tile[ d_idx ][ key_col ] where d_idx in 0..15, key_col in 0..15.
        // So load with row = thread_row (d index), col = thread_col (key index)
        if (thread_row < 16 && thread_col < 16) {
            int d_ = d_base + thread_row;
            int key = c0 + thread_col;
            k_tile[thread_row][thread_col] = (key < p.n && d_ < p.d) ? k[key * p.ks + d_] : _Float16(0);
        }
        __syncthreads();

        // Each thread computes a 4x4 block of the 16x16 output: rows (thread_row*4 + ii), cols (thread_col*4 + jj)
        // but we need to constrain to the actual 16x16? Actually, each thread handles 4x4 region:
        // rows: thread_row*4 + ii for ii=0..3; cols: thread_col*4 + jj for jj=0..3.
        // This covers the whole 16x16 because 4 threads per row/col dimension (4*4=16).
        // For each, we need dot product over d dimension (0..15).
        for (int ii = 0; ii < 4; ++ii) {
            for (int jj = 0; jj < 4; ++jj) {
                int row = thread_row * 4 + ii;
                int col = thread_col * 4 + jj;
                float dot = 0.f;
                for (int kk = 0; kk < 16; ++kk) {
                    dot += float(q_tile[row][kk]) * float(k_tile[kk][col]);
                }
                acc[ii][jj] += dot;
            }
        }
        __syncthreads();
    }

    float inv_sqrt_d = 1.0f / sqrtf(float(p.d));
    for (int ii = 0; ii < 4; ++ii) {
        for (int jj = 0; jj < 4; ++jj) {
            int r = r0 + thread_row * 4 + ii;
            int c = c0 + thread_col * 4 + jj;
            if (r < p.m && c < p.n) {
                float val = acc[ii][jj] * inv_sqrt_d;
                out[r * p.ss + c] = p.accepts(r, c) ? val : -INFINITY;
            }
        }
    }
}

__global__ void normalize(const float* __restrict__ x,
                          _Float16* __restrict__ prob,
                          float* __restrict__ lse,
                          Plan p) {
    __shared__ float peaks[2], sums[2];
    int row = blockIdx.x;
    int lane = threadIdx.x % 64;
    int wave = threadIdx.x / 64;

    float peak = -INFINITY;
    for (int c = threadIdx.x; c < p.n; c += 128) {
        peak = fmaxf(peak, x[row * p.ss + c]);
    }
    peak = wave_max(peak);
    if (lane == 0) peaks[wave] = peak;
    __syncthreads();
    peak = fmaxf(peaks[0], peaks[1]);

    float sum = 0.f;
    if (isfinite(peak)) {
        for (int c = threadIdx.x; c < p.n; c += 128) {
            sum += expf(x[row * p.ss + c] - peak);
        }
    }
    sum = wave_sum(sum);
    if (lane == 0) sums[wave] = sum;
    __syncthreads();
    sum = sums[0] + sums[1];

    for (int c = threadIdx.x; c < p.ps; c += 128) {
        float pval = 0.f;
        if (c < p.n && sum > 0.f) {
            pval = expf(x[row * p.ss + c] - peak) / sum;
        }
        prob[row * p.ps + c] = _Float16(pval);
    }
    if (threadIdx.x == 0) {
        lse[row] = (sum > 0.f) ? (peak + logf(sum)) : -INFINITY;
    }
}

__global__ void project(const _Float16* __restrict__ prob,
                        const _Float16* __restrict__ value,
                        _Float16* __restrict__ out,
                        Plan p) {
    __shared__ _Float16 p_tile[16][16];
    __shared__ _Float16 v_tile[16][16];

    int r0 = blockIdx.y * 16;   // result row
    int c0 = blockIdx.x * 16;   // value column
    int thread_row = threadIdx.x / 16;
    int thread_col = threadIdx.x % 16;

    float acc[4][4] = {{0}};

    int n_tiles = (p.n + 15) / 16;
    for (int n_idx = 0; n_idx < n_tiles; ++n_idx) {
        int n_base = n_idx * 16;

        // Load probability tile [r0:r0+16, n_base:n_base+16]
        if (thread_row < 16 && thread_col < 16) {
            int r = r0 + thread_row;
            int c = n_base + thread_col;
            p_tile[thread_row][thread_col] = (r < p.m && c < p.n) ? prob[r * p.ps + c] : _Float16(0);
        }

        // Load value tile [n_base:n_base+16, c0:c0+16]
        if (thread_row < 16 && thread_col < 16) {
            int n_ = n_base + thread_row;
            int vc = c0 + thread_col;
            v_tile[thread_row][thread_col] = (n_ < p.n && vc < p.v) ? value[n_ * p.vs + vc] : _Float16(0);
        }
        __syncthreads();

        for (int ii = 0; ii < 4; ++ii) {
            for (int jj = 0; jj < 4; ++jj) {
                int row = thread_row * 4 + ii;
                int col = thread_col * 4 + jj;
                float dot = 0.f;
                for (int kk = 0; kk < 16; ++kk) {
                    dot += float(p_tile[row][kk]) * float(v_tile[kk][col]);
                }
                acc[ii][jj] += dot;
            }
        }
        __syncthreads();
    }

    for (int ii = 0; ii < 4; ++ii) {
        for (int jj = 0; jj < 4; ++jj) {
            int r = r0 + thread_row * 4 + ii;
            int c = c0 + thread_col * 4 + jj;
            if (r < p.m && c < p.v) {
                out[r * p.v + c] = _Float16(acc[ii][jj]);
            }
        }
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* v) {
    Plan p(v);
    size_t score_bytes = size_t(p.m) * p.ss * 4;
    size_t prob_bytes = size_t(p.m) * p.ps * 2;
    // align scores to 256, then probabilities after that, total aligned?
    // Actually workspace layout: scores at offset 0, probabilities at Workspace::offset(p)
    // So total = offset + prob_bytes.
    // But we must ensure the whole allocation is correctly sized.
    size_t offset = (score_bytes + 255) & ~size_t(255);
    return offset + prob_bytes;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z,
                            void* out, void* raw,
                            const int64_t* v, hipStream_t stream) {
    Plan p(v);
    Workspace w;
    w.scores = (float*)raw;
    w.probabilities = (_Float16*)((char*)raw + ((size_t(p.m) * p.ss * 4 + 255) & ~size_t(255)));

    // LSE offset: aligned after M*V halfs
    size_t out_half_bytes = size_t(p.m) * p.v * 2;
    size_t lse_offset = (out_half_bytes + 3) & ~size_t(3);
    float* lse = (float*)((char*)out + lse_offset);

    dim3 score_blocks((p.n + 15) / 16, (p.m + 15) / 16);
    scores<<<score_blocks, 64, 0, stream>>>((const _Float16*)x, (const _Float16*)y, w.scores, p);

    normalize<<<p.m, 128, 0, stream>>>(w.scores, w.probabilities, lse, p);

    dim3 proj_blocks((p.v + 15) / 16, (p.m + 15) / 16);
    project<<<proj_blocks, 64, 0, stream>>>(w.probabilities, (const _Float16*)z, (_Float16*)out, p);

    return int(hipGetLastError());
}
