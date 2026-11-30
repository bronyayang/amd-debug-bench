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

// Full 64‑lane wave reductions for gfx90a (wave_size=64)
__device__ float wave_max(float x) {
    // butterfly within half‑waves (width 32)
    for(int delta=16;delta;delta/=2) x=fmaxf(x,__shfl_xor(x,delta,32));
    // cross the two half‑waves (width 64)
    x = fmaxf(x, __shfl_xor(x, 32, 64));
    return x;
}
__device__ float wave_sum(float x) {
    for(int delta=16;delta;delta/=2) x+=__shfl_xor(x,delta,32);
    x += __shfl_xor(x, 32, 64);
    return x;
}

__global__ void scores(const _Float16* q,const _Float16* k,float* out,Plan p) {
    __shared__ _Float16 a[16][16],b[16][16];
    int lane=threadIdx.x,r0=blockIdx.y*16,c0=blockIdx.x*16;
    Float4 acc={0,0,0,0};
    for(int base=0;base<p.d;base+=16) {
        for(int i=lane;i<256;i+=64) {
            int r=i/16,c=i%16,physical=c^((r&3)*4);
            a[r][physical]=(r0+r<p.m && base+c<p.d)?q[(r0+r)*p.qs+base+c]:_Float16(0);
            b[r][physical]=(c0+c<p.n && base+r<p.d)?k[(c0+c)*p.ks+base+r]:_Float16(0);
        }
        __syncthreads();
        Half4 av,bv;
        for(int j=0;j<4;++j) {
            int ar=lane%16,ac=(lane/16)*4+j,br=ac,bc=ar;
            av[j]=a[ar][ac^((ar&3)*4)];
            bv[j]=b[br][bc^((br&3)*4)];
        }
        acc=__builtin_amdgcn_mfma_f32_16x16x16f16(av,bv,acc,0,0,0);
        __syncthreads();
    }
    for(int j=0;j<4;++j) {
        int r=r0+(lane/16)*4+j,c=c0+lane%16;
        if(r<p.m && c<p.n) out[r*p.ss+c]=p.accepts(r,c)?acc[j]/sqrtf(float(p.d)):-INFINITY;
    }
}

__global__ void normalize(const float* x,_Float16* prob,float* lse,Plan p) {
    __shared__ float peaks[2],sums[2];
    int row=blockIdx.x,lane=threadIdx.x%64,wave=threadIdx.x/64;
    float peak=-INFINITY;
    for(int c=threadIdx.x;c<p.n;c+=128) peak=fmaxf(peak,x[row*p.ss+c]);
    peak=wave_max(peak);
    if(lane==0) peaks[wave]=peak;
    __syncthreads();
    peak=fmaxf(peaks[0],peaks[1]);

    // empty row
    if(peak == -INFINITY) {
        for(int c=threadIdx.x;c<p.ps;c+=128) prob[row*p.ps+c]=_Float16(0);
        if(threadIdx.x==0) lse[row]=-INFINITY;
        return;
    }

    // row contains +infinity scores
    if(peak == INFINITY) {
        int inf_cnt=0;
        for(int c=threadIdx.x;c<p.n;c+=128) if(x[row*p.ss+c]==INFINITY) inf_cnt++;
        // wave‑reduce the integer count (reuse the float pattern, N≤256 fits exactly)
        for(int delta=16;delta;delta/=2) inf_cnt += __shfl_xor(inf_cnt, delta, 32);
        inf_cnt += __shfl_xor(inf_cnt, 32, 64);
        if(lane==0) sums[wave]=(float)inf_cnt;
        __syncthreads();
        inf_cnt = (int)sums[0] + (int)sums[1];
        float prob_val = (inf_cnt>0) ? 1.0f/inf_cnt : 0.0f;
        for(int c=threadIdx.x;c<p.ps;c+=128)
            prob[row*p.ps+c]=(c<p.n && x[row*p.ss+c]==INFINITY)?_Float16(prob_val):_Float16(0);
        if(threadIdx.x==0) lse[row]=INFINITY;
        return;
    }

    // normal finite row
    float sum=0;
    for(int c=threadIdx.x;c<p.n;c+=128) sum+=expf(x[row*p.ss+c]-peak);
    sum=wave_sum(sum);
    if(lane==0) sums[wave]=sum;
    __syncthreads();
    sum=sums[0]+sums[1];
    for(int c=threadIdx.x;c<p.ps;c+=128)
        prob[row*p.ps+c]=(c<p.n)?_Float16(expf(x[row*p.ss+c]-peak)/sum):_Float16(0);
    if(threadIdx.x==0) lse[row]=peak+logf(sum);
}

__global__ void project(const _Float16* prob,const _Float16* value,_Float16* out,Plan p) {
    __shared__ _Float16 a[16][16],b[16][16];
    int lane=threadIdx.x,r0=blockIdx.y*16,c0=blockIdx.x*16;
    Float4 acc={0,0,0,0};
    for(int base=0;base<p.n;base+=16) {
        for(int i=lane;i<256;i+=64) {
            int r=i/16,c=i%16,physical=c^((r&3)*4);
            a[r][physical]=(r0+r<p.m && base+c<p.n)?prob[(r0+r)*p.ps+base+c]:_Float16(0);
            b[r][physical]=(base+r<p.n && c0+c<p.v)?value[(base+r)*p.vs+c0+c]:_Float16(0);
        }
        __syncthreads();
        Half4 av,bv;
        for(int j=0;j<4;++j) {
            int ar=lane%16,ac=(lane/16)*4+j,br=ac,bc=ar;
            av[j]=a[ar][ac^((ar&3)*4)];
            bv[j]=b[br][bc^((br&3)*4)];
        }
        acc=__builtin_amdgcn_mfma_f32_16x16x16f16(av,bv,acc,0,0,0);
        __syncthreads();
    }
    for(int j=0;j<4;++j) {
        int r=r0+(lane/16)*4+j,c=c0+lane%16;
        if(r<p.m && c<p.v) out[r*p.v+c]=_Float16(acc[j]);
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* v) {
    Plan p(v);
    return Workspace::offset(p)+size_t(p.m)*p.ps*2;
}

extern "C" int bench_launch(const void* x,const void* y,const void* z,void* out,
                            void* raw,const int64_t* v,hipStream_t stream) {
    Plan p(v);
    Workspace w{(float*)raw,(_Float16*)((char*)raw+Workspace::offset(p))};
    float* lse=(float*)((char*)out+((size_t(p.m)*p.v*2+3)&~size_t(3)));
    scores<<<dim3((p.n+15)/16,(p.m+15)/16),64,0,stream>>>((const _Float16*)x,(const _Float16*)y,w.scores,p);
    normalize<<<p.m,128,0,stream>>>(w.scores,w.probabilities,lse,p);
    project<<<dim3((p.v+15)/16,(p.m+15)/16),64,0,stream>>>(w.probabilities,(const _Float16*)z,(_Float16*)out,p);
    return int(hipGetLastError());
}
