#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int m,n,k,tile,requested,actual,blocks_per_split,physical; };
__global__ void produce(const double* a,const double* b,double* partial,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x,split=blockIdx.y;
    if(i>=p.m*p.n) return;
    double value=0;
    int first=split*p.blocks_per_split*p.tile;
    for(int block=0;block<p.blocks_per_split;++block)
        for(int j=0;j<p.tile;++j) {
            int q=first+block*p.tile+j;
            if(q<p.physical) value+=a[(i/p.n)*p.physical+q]*b[q*p.n+i%p.n];
        }
    partial[split*p.m*p.n+i]=value;
}
__global__ void reduce_epilogue(const double* partial,const double* extras,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x,count=p.m*p.n;
    if(i>=count) return;
    double value=0;
    for(int split=0;split<p.actual;++split) value+=partial[split*count+i];
    out[i]=value*extras[count+i]+extras[i];
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*p[1]*p[4]*8; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    int blocks=(p[2]+p[3]-1)/p[3],per=(blocks+p[4]-1)/p[4];
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),int(p[4]),(blocks+per-1)/per,per,int((blocks+p[4])*p[3])};
    produce<<<dim3((plan.m*plan.n+63)/64,plan.actual),64,0,stream>>>((const double*)x,(const double*)y,(double*)workspace,plan);
    reduce_epilogue<<<(plan.m*plan.n+63)/64,64,0,stream>>>((const double*)workspace,(const double*)z,(double*)output,plan);
    return int(hipGetLastError());
}
