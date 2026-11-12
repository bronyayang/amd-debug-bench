#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int m,n,d,v; int64_t ors,ocs,drs,dcs; };
__global__ void preprocess(const double* o,const double* dout,double* delta,Plan p) {
    int r=blockIdx.x*blockDim.x+threadIdx.x;
    if(r>=p.m) return;
    double sum=0;
    for(int j=0;j<p.v;++j) {
        int64_t do_address=r*p.ors+j*p.ocs;
        sum+=o[r*p.ors+j*p.ocs]*dout[do_address];
    }
    delta[r]=sum;
}
__global__ void recompute(const double* qkv,double* prob,Plan p) {
    int r=blockIdx.x*blockDim.x+threadIdx.x;
    if(r>=p.m) return;
    const double* k=qkv+p.m*p.d;double peak=-INFINITY,total=0;
    for(int t=0;t<p.n;++t) {
        double value=0;
        for(int j=0;j<p.d;++j) value+=qkv[r*p.d+j]*k[t*p.d+j];
        value/=sqrt(double(p.d));prob[r*p.n+t]=value;peak=fmax(peak,value);
    }
    for(int t=0;t<p.n;++t) total+=exp(prob[r*p.n+t]-peak);
    for(int t=0;t<p.n;++t) prob[r*p.n+t]=exp(prob[r*p.n+t]-peak)/total;
}
__device__ double ds(int r,int t,const double* v,const double* dout,const double* prob,const double* delta,Plan p) {
    double dp=0;
    for(int j=0;j<p.v;++j) dp+=dout[r*p.drs+j*p.dcs]*v[t*p.v+j];
    return prob[r*p.n+t]*(dp-delta[r])/sqrt(double(p.d));
}
__global__ void backward(const double* qkv,const double* dout,const double* work,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x,total=p.m*p.d+p.n*p.d+p.n*p.v;
    if(i>=total) return;
    const double* q=qkv;const double* k=q+p.m*p.d;const double* v=k+p.n*p.d;
    const double* delta=work;const double* prob=work+p.m;double value=0;
    if(i<p.m*p.d) {
        int r=i/p.d,j=i%p.d;
        for(int t=0;t<p.n;++t) value+=ds(r,t,v,dout,prob,delta,p)*k[t*p.d+j];
    } else if(i<p.m*p.d+p.n*p.d) {
        int t=(i-p.m*p.d)/p.d,j=(i-p.m*p.d)%p.d;
        for(int r=0;r<p.m;++r) value+=ds(r,t,v,dout,prob,delta,p)*q[r*p.d+j];
    } else {
        int t=(i-p.m*p.d-p.n*p.d)/p.v,j=(i-p.m*p.d-p.n*p.d)%p.v;
        for(int r=0;r<p.m;++r) value+=prob[r*p.n+t]*dout[r*p.drs+j*p.dcs];
    }
    out[i]=value;
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*(p[1]+1)*8; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),p[4],p[5],p[6],p[7]};
    auto work=(double*)workspace;
    preprocess<<<(plan.m+63)/64,64,0,stream>>>((const double*)y,(const double*)z,work,plan);
    recompute<<<(plan.m+63)/64,64,0,stream>>>((const double*)x,work+plan.m,plan);
    int total=plan.m*plan.d+plan.n*plan.d+plan.n*plan.v;
    backward<<<(total+63)/64,64,0,stream>>>((const double*)x,(const double*)z,work,(double*)output,plan);
    return int(hipGetLastError());
}
