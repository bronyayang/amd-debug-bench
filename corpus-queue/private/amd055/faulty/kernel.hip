#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int m,n,d,v,mask_columns; };
__global__ void scores(const double* q,const double* k,double* s,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.m*p.n) return;
    int r=i/p.n,c=i%p.n; double a=0;
    for(int j=0;j<p.d;++j) a+=q[r*p.d+j]*k[c*p.d+j];
    s[i]=c<p.mask_columns ? a/sqrt(double(p.d)) : -INFINITY;
}
__global__ void normalize(double* s,Plan p) {
    int r=blockIdx.x*blockDim.x+threadIdx.x;
    if(r>=p.m) return;
    double m=-INFINITY,total=0;
    for(int j=0;j<p.n;++j) m=fmax(m,s[r*p.n+j]);
    for(int j=0;j<p.n;++j) total+=exp(s[r*p.n+j]-m);
    for(int j=0;j<p.n;++j) s[r*p.n+j]=exp(s[r*p.n+j]-m)/total;
}
__global__ void project(const double* s,const double* v,double* o,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.m*p.v) return;
    double a=0;
    for(int j=0;j<p.n;++j) a+=s[(i/p.v)*p.n+j]*v[j*p.v+i%p.v];
    o[i]=a;
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*p[1]*8; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),int(p[3])};
    auto s=static_cast<double*>(workspace);
    scores<<<(plan.m*plan.n+127)/128,128,0,stream>>>((const double*)x,(const double*)y,s,plan);
    normalize<<<(plan.m+63)/64,64,0,stream>>>(s,plan);
    project<<<(plan.m*plan.v+127)/128,128,0,stream>>>(s,(const double*)z,(double*)output,plan);
    return int(hipGetLastError());
}
