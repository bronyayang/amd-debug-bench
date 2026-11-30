#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int rows,keys,width,value_width,tile,explicit_mask,elementwise_bias; };

__global__ void online_attention(const double* q,const double* kv,const double* bias,double* out,Plan p) {
    int r=blockIdx.x, col=threadIdx.x;
    if(col > p.value_width) return;        // only threads 0..V (V+1 threads total)
    const double* values = kv + p.keys * p.width;
    double maximum = -INFINITY, denominator = 0.0, numerator = 0.0;

    for(int start=0; start < p.keys; start += p.tile) {
        double next = maximum;
        // find max in this tile
        for(int j=start; j < min(start + p.tile, p.keys); ++j) {
            double score = bias[r * p.keys + j];
            for(int d=0; d < p.width; ++d)
                score += q[r * p.width + d] * kv[j * p.width + d];
            next = fmax(next, score);
        }
        // rescale running sums
        double old = isinf(maximum) ? 0.0 : exp(maximum - next);
        denominator *= old;
        numerator   *= old;
        // accumulate tile
        for(int j=start; j < min(start + p.tile, p.keys); ++j) {
            double score = bias[r * p.keys + j];
            for(int d=0; d < p.width; ++d)
                score += q[r * p.width + d] * kv[j * p.width + d];
            double weight = isinf(score) ? 0.0 : exp(score - next);
            denominator += weight;
            if(col < p.value_width)
                numerator += weight * values[j * p.value_width + col];
        }
        maximum = next;
    }

    // store output: attention values or LSE, with safe handling of empty rows
    if(col == p.value_width) {
        out[r * (p.value_width + 1) + col] = (denominator == 0.0) ? -INFINITY : (maximum + log(denominator));
    } else {
        out[r * (p.value_width + 1) + col] = (denominator == 0.0) ? 0.0 : (numerator / denominator);
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),int(p[4]),int(p[5]),int(p[6])};
    online_attention<<<plan.rows, 64, 0, stream>>>(
        (const double*)x, (const double*)y, (const double*)z, (double*)output, plan);
    return int(hipGetLastError());
}
