#include <hip/hip_runtime.h>
#include <stdint.h>

using Short4 = short __attribute__((ext_vector_type(4)));
using Float4 = float __attribute__((ext_vector_type(4)));
struct Plan {
    int groups,m,n,k0,delta,tile,splits,ta,tb,pad;
    float alpha,beta;
    Plan(const int64_t* p):groups(p[0]),m(p[1]),n(p[2]),k0(p[3]),delta(p[4]),
        tile(p[5]),splits(p[6]),ta(p[7]),tb(p[8]),pad(p[9]),alpha(p[10]/4.f),beta(p[11]/4.f) {}
};
struct Descriptor { int k,as,bs; size_t ao,bo; };
__device__ Descriptor describe(Plan p,int group) {
    int k=p.k0+(group%2)*p.delta;
    Descriptor d{k,(p.ta?p.m:k)+p.pad,(p.tb?k:p.n)+p.pad,0,0};
    for(int g=0;g<group;++g) {
        int previous=p.k0+(g%2)*p.delta;
        d.ao+=size_t(p.ta?previous:p.m)*((p.ta?p.m:previous)+p.pad);
        d.bo+=size_t(p.tb?p.n:previous)*((p.tb?previous:p.n)+p.pad);
    }
    return d;
}
__device__ void load(const uint16_t* a,const uint16_t* b,uint16_t* sa,uint16_t* sb,
                     int r0,int c0,int first,Descriptor d,Plan p) {
    for(int i=threadIdx.x;i<16*p.tile;i+=64) {
        int r=i/p.tile,c=i%p.tile;
        size_t at=p.ta?size_t(first+c)*d.as+r0+r:size_t(r0+r)*d.as+first+c;
        sa[i]=(r0+r<p.m && first+c<d.k)?a[d.ao+at]:0;
    }
    for(int i=threadIdx.x;i<p.tile*16;i+=64) {
        int r=i/16,c=i%16;
        size_t at=p.tb?size_t(c0+c)*d.bs+first+r:size_t(first+r)*d.bs+c0+c;
        sb[r*16+(c^((r&3)*4))]=(first+r<d.k && c0+c<p.n)?b[d.bo+at]:0;
    }
}
__device__ Float4 multiply(const uint16_t* a,const uint16_t* b,int tile,Float4 acc) {
    int lane=threadIdx.x;
    for(int base=0;base<tile;base+=16) {
        Short4 av,bv;
        for(int j=0;j<4;++j) {
            int k=base+(lane/16)*4+j;
            av[j]=__builtin_bit_cast(short,a[(lane%16)*tile+k]);
            bv[j]=__builtin_bit_cast(short,b[k*16+((lane%16)^((k&3)*4))]);
        }
        acc=__builtin_amdgcn_mfma_f32_16x16x16bf16_1k(av,bv,acc,0,0,0);
    }
    return acc;
}
__global__ void partial(const uint16_t* a,const uint16_t* b,float* work,Plan p) {
    __shared__ uint16_t aa[2][16*64],bb[2][64*16];
    int group=blockIdx.z/p.splits,split=blockIdx.z%p.splits;
    int r0=blockIdx.y*16,c0=blockIdx.x*16;
    Descriptor d=describe(p,group);
    int blocks=(d.k+p.tile-1)/p.tile;
    int extent=(d.k+p.splits-1)/p.splits;
    int begin=split*extent,end=min(d.k,begin+extent),slot=0;
    Float4 acc={0,0,0,0};
    for(int first=begin;first<end;first+=p.tile) {
        load(a,b,aa[slot],bb[slot],r0,c0,first,d,p);
        __syncthreads();
        acc=multiply(aa[slot],bb[slot],p.tile,acc);
        __syncthreads();
        slot^=1;
    }
    int lane=threadIdx.x;
    int row = r0 + (lane % 16);
    int col_start = c0 + 4 * (lane / 16);
    for(int j=0;j<4;++j) {
        int col = col_start + j;
        if(row < p.m && col < p.n)
            work[((group*p.splits+split)*p.m+row)*p.n+col] = acc[j];
    }
}
__global__ void epilogue(const float* work,const float* residual,float* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.groups*p.m*p.n) return;
    int group=i/(p.m*p.n),within=i%(p.m*p.n);
    float sum=0;
    for(int s=0;s<p.splits;++s) sum+=work[(group*p.splits+s)*p.m*p.n+within];
    out[i]=p.alpha*sum+p.beta*residual[i];
}
extern "C" size_t bench_workspace_bytes(const int64_t* v) {
    Plan p(v); return size_t(p.groups)*p.splits*p.m*p.n*4;
}
extern "C" int bench_launch(const void* x,const void* y,const void* z,void* out,
                            void* raw,const int64_t* v,hipStream_t stream) {
    Plan p(v);
    partial<<<dim3((p.n+15)/16,(p.m+15)/16,p.groups*p.splits),64,0,stream>>>(
        (const uint16_t*)x,(const uint16_t*)y,(float*)raw,p);
    epilogue<<<(p.groups*p.m*p.n+127)/128,128,0,stream>>>((const float*)raw,(const float*)z,(float*)out,p);
    return int(hipGetLastError());
}
