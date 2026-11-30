#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int m,n,k,tile,requested,actual,blocks_per_split; };
__global__ void produce(const double* a,const double* b,double* partial,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x,split=blockIdx.y;
    if(i>=p.m*p.n) return;
    double value=0;
    int row=i/p.n;
    int col=i%p.n;
    int first=split*p.blocks_per_split*p.tile;
    int last=min((split+1)*p.blocks_per_split*p.tile, p.k);
    for(int q=first;q<last;++q) {
        value+=a[row*((p.k+p.tile-1)/p.tile+p.requested)*p.tile+q]*b[q*p.n+col];
    }
    partial[split*p.m*p.n+i]=value;
}
__global__ void reduce_epilogue(const double* partial,const double* add,const double* mul,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x,count=p.m*p.n;
    if(i>=count) return;
    double value=0;
    for(int split=0;split<p.actual;++split) value+=partial[split*count+i];
    out[i]=value*mul[i]+add[i];
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { 
    int blocks=(p[2]+p[3]-1)/p[3];
    int actual=(blocks+p[4]-1)/p[4];
    return (int64_t)actual*p[0]*p[1]*8; 
}
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    int blocks=(p[2]+p[3]-1)/p[3];
    int actual=(blocks+p[4]-1)/p[4];
    int per=(blocks+actual-1)/actual;
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),int(p[4]),actual,per};
    produce<<<dim3((plan.m*plan.n+63)/64,plan.actual),64,0,stream>>>((const double*)x,(const double*)y,(double*)workspace,plan);
    const double* z_ptr=(const double*)z;
    const double* add_ptr=z_ptr;
    const double* mul_ptr=z_ptr+plan.m*plan.n;
    reduce_epilogue<<<(plan.m*plan.n+63)/64,64,0,stream>>>((const double*)workspace,add_ptr,mul_ptr,(double*)output,plan);
    return int(hipGetLastError());
}
