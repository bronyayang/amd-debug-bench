#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int tokens,experts,topk,width; };

__global__ void sort_routes(const double* routes,int* reverse,int* sorted,Plan p) {
    if(threadIdx.x) return;
    int count=p.tokens*p.topk,slot=0;
    for(int e=0;e<p.experts;++e)
        for(int i=0;i<count;++i)
            if(int(routes[i])==e && routes[count+i]!=0) { reverse[i]=slot;sorted[slot++]=i; }
    for(int i=slot;i<count;++i) sorted[i]=-1;
}

__global__ void expert_stage(const double* x,const double* weights,const double* routes,const int* sorted,double* projected,Plan p) {
    int index=blockIdx.x*blockDim.x+threadIdx.x,count=p.tokens*p.topk;
    if(index>=count*p.width) return;
    int slot=index/p.width,d=index%p.width,route=sorted[slot];
    if(route<0) { projected[index]=0; return; }
    int expert_id = int(routes[route]);
    double w = routes[count + route];
    projected[index] = x[(route / p.topk) * p.width + d] *
                       weights[expert_id * p.width + d] *
                       w;
}

__global__ void scatter(const int* reverse,const double* projected,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.tokens*p.width) return;
    int t=i/p.width,d=i%p.width;double sum=0;
    for(int j=0;j<p.topk;++j) {
        int slot=reverse[t*p.topk+j];
        if(slot>=0) sum+=projected[slot*p.width+d];
    }
    out[i]=sum;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    int count = int(p[0]) * int(p[2]);
    return count * sizeof(double) + 2 * count * sizeof(int);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3])};
    int count = plan.tokens * plan.topk;
    double* projected = (double*)workspace;
    int* reverse = (int*)(projected + count);
    int* sorted = reverse + count;

    sort_routes<<<1,64,0,stream>>>((const double*)z, reverse, sorted, plan);

    int threads = 128;
    int blocks = (count * plan.width + threads - 1) / threads;
    expert_stage<<<blocks, threads, 0, stream>>>((const double*)x, (const double*)y, (const double*)z, sorted, projected, plan);

    blocks = (plan.tokens * plan.width + threads - 1) / threads;
    scatter<<<blocks, threads, 0, stream>>>(reverse, projected, (double*)output, plan);

    return int(hipGetLastError());
}
