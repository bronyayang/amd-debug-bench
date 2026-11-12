#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int m,n,d,block; int64_t pitch,voffset; };
__global__ void gather_cache(const double* cache,const double* table,double* dense,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.n*p.d) return;
    int token=i/p.d,d=i%p.d,physical=int(table[token/p.block]);
    int64_t address=physical*p.pitch+(token%p.block)*p.d+d;
    dense[i]=cache[address];dense[p.n*p.d+i]=cache[p.voffset+address];
}
__global__ void attention(const double* q,const double* dense,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.m*p.d) return;
    int r=i/p.d,j=i%p.d;double maximum=-INFINITY,denom=0,numer=0;
    for(int t=0;t<p.n;++t) {
        double score=0;
        for(int d=0;d<p.d;++d) score+=q[r*p.d+d]*dense[t*p.d+d];
        score/=sqrt(double(p.d));double next=fmax(maximum,score);
        double old=isinf(maximum) ? 0 : exp(maximum-next),weight=exp(score-next);
        numer=numer*old+weight*dense[p.n*p.d+t*p.d+j];denom=denom*old+weight;maximum=next;
    }
    out[i]=numer/denom;
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[1]*p[2]*16; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    int64_t physical_pitch=p[3]*p[2]*(p[4]?2:1)+p[5];
    int pages=(p[1]+p[3]-1)/p[3]+2;
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),physical_pitch,p[4]?p[3]*p[2]:pages*physical_pitch};
    gather_cache<<<(plan.n*plan.d+127)/128,128,0,stream>>>((const double*)y,(const double*)z,(double*)workspace,plan);
    attention<<<(plan.m*plan.d+63)/64,64,0,stream>>>((const double*)x,(const double*)workspace,(double*)output,plan);
    return int(hipGetLastError());
}
