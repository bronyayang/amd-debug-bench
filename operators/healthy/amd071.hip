#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int m,n,d,splits; };
__global__ void split_attention(const double* q,const double* k,const double* v,double* work,Plan p) {
    int row=blockIdx.x,split=blockIdx.y,col=threadIdx.x;
    if(col>p.d) return;
    int per=p.n/p.splits,first=split*per,last=split==p.splits-1 ? p.n : first+per;
    if(first>=last) return;
    double peak=-INFINITY,sum=0,value=0;
    for(int t=first;t<last;++t) {
        double score=0;
        for(int j=0;j<p.d;++j) score+=q[row*p.d+j]*k[t*p.d+j];
        score/=sqrt(double(p.d));double next=fmax(peak,score);
        double old=isinf(peak) ? 0 : exp(peak-next),weight=exp(score-next);
        sum=sum*old+weight;if(col<p.d) value=value*old+weight*v[t*p.d+col];peak=next;
    }
    work[(row*p.splits+split)*(p.d+1)+col]=col==p.d ? peak+log(sum) : value/sum;
}
__global__ void merge(const double* work,double* out,Plan p) {
    int row=blockIdx.x,col=threadIdx.x;
    if(col>p.d) return;
    const int first = p.n<p.splits ? p.splits-1 : 0;
    double peak=-INFINITY,sum=0,value=0;
    for(int split=first;split<p.splits;++split) {
        int base=(row*p.splits+split)*(p.d+1);double lse=work[base+p.d];
        double next=fmax(peak,lse),old=isinf(peak)?0:exp(peak-next),weight=exp(lse-next);
        sum=sum*old+weight;
        if(col<p.d) value=value*old+weight*work[base+col];peak=next;
    }
    out[row*(p.d+1)+col]=col==p.d ? peak+log(sum) : value/sum;
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*p[3]*(p[2]+1)*8; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3])};
    split_attention<<<dim3(plan.m,plan.splits),64,0,stream>>>((const double*)x,(const double*)y,(const double*)z,(double*)workspace,plan);
    merge<<<plan.m,64,0,stream>>>((const double*)workspace,(double*)output,plan);
    return int(hipGetLastError());
}
