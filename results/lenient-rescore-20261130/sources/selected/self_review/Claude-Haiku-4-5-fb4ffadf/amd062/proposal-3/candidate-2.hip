#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int rows,cols,splits,padded; };
__global__ void partials(const double* x,double* scratch,Plan p) {
    int r=blockIdx.x,split=threadIdx.x;
    if(split>=p.padded) return;
    
    double sum=0,squared=0;
    if(split<p.splits) {
        for(int j=split;j<p.cols;j+=p.splits) { 
            double v=x[r*p.cols+j]; 
            sum+=v; 
            squared+=v*v; 
        }
    }
    scratch[(r*p.padded+split)*2]=sum;
    scratch[(r*p.padded+split)*2+1]=squared;
}
__global__ void apply(const double* x,const double* gamma,const double* scratch,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.rows*p.cols) return;
    int r=i/p.cols; double sum=0,squared=0;
    for(int split=0;split<p.padded;++split) {
        sum+=scratch[(r*p.padded+split)*2];
        squared+=scratch[(r*p.padded+split)*2+1];
    }
    double mean=sum/p.cols;
    out[i]=(x[i]-mean)*gamma[i%p.cols]/sqrt(fmax(0.,squared/p.cols-mean*mean)+1.0/16);
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*p[3]*16; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3])};
    partials<<<plan.rows,64,0,stream>>>((const double*)x,(double*)workspace,plan);
    apply<<<(plan.rows*plan.cols+127)/128,128,0,stream>>>((const double*)x,(const double*)y,(const double*)workspace,(double*)output,plan);
    return int(hipGetLastError());
}
