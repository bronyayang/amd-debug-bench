#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int segments,length,k,radix_bits; };
__global__ void choose_threshold(const int* keys,int* threshold,Plan p) {
    __shared__ int histogram[256];
    for(int i=threadIdx.x;i<256;i+=blockDim.x) histogram[i]=0;
    __syncthreads();
    if(threadIdx.x) return;
    int s=blockIdx.x,remaining=8,prefix=0,rank=p.k;
    while(remaining>0) {
        int width=(remaining < p.radix_bits ? remaining : p.radix_bits);
        int shift=remaining-width;
        int active=1<<width;
        for(int b=0;b<active;++b) histogram[b]=0;
        for(int j=0;j<p.length;++j) {
            int key=keys[s*p.length+j];
            if((key>>remaining)==prefix) ++histogram[(key>>shift)&(active-1)];
        }
        int pivot=0;
        for(int b=active-1;b>=0;--b) {
            if(rank>histogram[b]) rank-=histogram[b];
            else { pivot=b;break; }
        }
        prefix=(prefix<<width)|pivot;
        remaining-=width;
    }
    threshold[s]=prefix;
}
__global__ void select_indices(const int* keys,const int* threshold,int* out,Plan p) {
    int s=blockIdx.x;
    if(threadIdx.x) return;
    int previous=-1;
    for(int rank=0;rank<p.k;++rank) {
        int best=-1;
        for(int i=0;i<p.length;++i) {
            int value=keys[s*p.length+i];
            bool after=previous<0 || value<keys[s*p.length+previous] || (value==keys[s*p.length+previous] && i>previous);
            if(value>=threshold[s] && after && (best<0 || value>keys[s*p.length+best] || (value==keys[s*p.length+best] && i<best))) best=i;
        }
        out[s*p.k+rank]=best;
        previous=best;
        if(best<0) { for(int j=rank+1;j<p.k;++j) out[s*p.k+j]=-1;break; }
    }
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*4; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3])};
    hipError_t err;
    choose_threshold<<<plan.segments,64,0,stream>>>((const int*)x,(int*)workspace,plan);
    err = hipGetLastError();
    if(err != hipSuccess) return int(err);
    select_indices<<<plan.segments,64,0,stream>>>((const int*)x,(const int*)workspace,(int*)output,plan);
    err = hipGetLastError();
    return int(err);
}
