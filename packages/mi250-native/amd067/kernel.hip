#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int routes,experts,tile; };
__global__ void count_routes(const int* ids,int* work,Plan p) {
    // One header and one suffix slot belong to the workspace layout.
    __shared__ int storage[66];
    for(int i=threadIdx.x;i<p.experts+2;i+=blockDim.x) storage[i]=0;
    __syncthreads();
    int* counts=storage+1;
    // Stable assignment is used so row identities have a reproducible contract.
    if(threadIdx.x==0) {
        for(int r=0;r<p.routes;++r) {
            int e=ids[r];
            if(e>=-1 && e<=p.experts) {
                int slot=counts[e]++;
                work[p.experts+2+r]=(e+1)*p.routes+slot;
            } else work[p.experts+2+r]=-1;
        }
    }
    __syncthreads();
    for(int i=threadIdx.x;i<p.experts+2;i+=blockDim.x) work[i]=storage[i];
}
__global__ void prefix_and_remap(const int* work,int* out,Plan p) {
    if(threadIdx.x) return;
    int starts[66],total=0;
    for(int e=-1;e<=p.experts;++e) {
        starts[e+1]=total;
        total+=((work[e+1]+p.tile-1)/p.tile)*p.tile;
        if(e>=0 && e<p.experts) { out[e]=work[e+1];out[p.experts+e]=starts[e+1]+work[e+1]; }
    }
    for(int r=0;r<p.routes;++r) {
        int row=work[p.experts+2+r];
        out[2*p.experts+r]=row<0 ? -1 : starts[row/p.routes]+row%p.routes;
    }
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return (p[0]+p[1]+2)*4; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2])};
    count_routes<<<1,64,0,stream>>>((const int*)x,(int*)workspace,plan);
    prefix_and_remap<<<1,64,0,stream>>>((const int*)workspace,(int*)output,plan);
    return int(hipGetLastError());
}
