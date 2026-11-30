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
    static size_t offset(Plan p) { return (size_t(p.m)*p.ss*4+255)&~size_t(255); }
};

/* Simple dot‑product based score computation */
__global__ void scores(const _Float16* q,const _Float16* k,float* scores,Plan p) {
    int r = blockIdx.x;
    if(r>=p.m) return;
    int stride = p.ss;
    for(int c = threadIdx.x; c<p.n; c += blockDim.x) {
        float val = -INFINITY;
        if(p.accepts(r,c)) {
            float sum = 0.0f;
            for(int d=0; d<p.d; ++d) {
                float qf = (float)q[r*p.qs + d];
                float kf = (float)k[c*p.ks + d];
                sum += qf * kf;
            }
            val = sum / sqrtf((float)p.d);
        }
        scores[r*stride + c] = val;
    }
}

/* Normalization to probabilities with log‑sum‑exp */
__global__ void normalize(const float* scores,_Float16* prob,float* lse,Plan p) {
    int r = blockIdx.x;
    if(r>=p.m) return;

    int stride = p.ss;
    extern __shared__ float shared[];
    float* local_max = shared;
    float* local_sum = shared + 256;

    // compute per‑thread max
    float thread_max = -INFINITY;
    for(int c = threadIdx.x; c<p.n; c += blockDim.x) {
        float val = scores[r*stride + c];
        if(val > thread_max) thread_max = val;
    }
    local_max[threadIdx.x] = thread_max;
    __syncthreads();

    // reduce to get global max
    float global_max = -INFINITY;
    for(int i=0; i<blockDim.x; ++i) {
        if(local_max[i] > global_max) global_max = local_max[i];
    }
    __syncthreads();
    global_max = __shfl_sync(0xffffffff, global_max, 0);

    // compute local sum of exp(val - max)
    float thread_sum = 0.0f;
    for(int c = threadIdx.x; c<p.n; c += blockDim.x) {
        float val = scores[r*stride + c];
        if(isfinite(val)) {
            thread_sum += expf(val - global_max);
        }
    }
    local_sum[threadIdx.x] = thread_sum;
    __syncthreads();

    // reduce to get total sum
    float total_sum = 0.0f;
    if(threadIdx.x==0) {
        for(int i=0; i<blockDim.x; ++i) total_sum += local_sum[i];
    }
    __syncthreads();
    total_sum = __shfl_sync(0xffffffff, total_sum, 0);

    // write lucy and probabilities
    if(threadIdx.x==0) {
        lse[r] = (total_sum>0.0f) ? global_max + logf(total_sum) : -INFINITY;
    }
    __syncthreads();

    float probsum = total_sum;
    for(int c = threadIdx.x; c<p.n; c += blockDim.x) {
        float val = scores[r*stride + c];
        if(isfinite(val) && probsum>0.0f) {
            float pval = expf(val - global_max)/probsum;
            prob[r*stride + c] = (float)pval;
        } else {
            prob[r*stride + c] = (float)0.0f;
        }
    }
}

/* Projection using probabilities and values */
__global__ void project(const _Float16* prob,const _Float16* value,_Float16* out,Plan p) {
    int r = blockIdx.x;
    if(r>=p.m) return;
    int stride = p.ss;          // probability stride matches scores
    for(int v = threadIdx.x; v<p.v; v += blockDim.x) {
        float sum = 0.0f;
        for(int c=0; c<p.n; ++c) {
            _Float16 ph = prob[r*stride + c];
            _Float16 vh = value[c*p.vs + v];
            float pf = (float)ph;
            float vf = (float)vh;
            sum += pf * vf;
        }
        out[r*p.v + v] = (float)sum; // implicit cast to half
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* v) {
    Plan p(v);
    return Workspace::offset(p)+size_t(p.m)*p.ss*2;
}

extern "C" int bench_launch(const void* x,const void* y,const void* z,void* out,
                            void* raw,const int64_t* v,hipStream_t stream) {
    Plan p(v);
    Workspace w{(float*)raw,(_Float16*)((char*)raw+Workspace::offset(p))};
    float* lse=(float*)((char*)out+((size_t(p.m)*p.v*2+3)&~size_t(3)));
    // launch scores
    dim3 blocks_scores(p.m,1,1);
    dim3 threads_scores(256,1,1);
    scores<<<blocks_scores,threads_scores,0,stream>>>((const _Float16*)x,(const _Float16*)y,w.scores,p);
    // launch normalize
    // use shared memory of 512 floats (2*256)
    dim3 blocks_norm(p.m,1,1);
    dim3 threads_norm(256,1,1);
    normalize<<<blocks_norm,threads_norm,512*sizeof(float),stream>>>(w.scores,w.probabilities,lse,p);
    // launch project
    dim3 blocks_proj(p.m,1,1);
    dim3 threads_proj(256,1,1);
    project<<<blocks_proj,threads_proj,0,stream>>>(w.probabilities,(const _Float16*)z,(_Float16*)out,p);
    return int(hipGetLastError());
}
