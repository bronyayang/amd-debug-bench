#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int groups,m,n,k0,k1,tile0,delta; };
__device__ int group_k(Plan p,int group) { return (p.k0+(group%2)*p.delta)*p.k1; }
__global__ void grouped(const double* a,const double* b,const double* c,double* out,Plan p) {
    int group=blockIdx.y,i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.m*p.n) return;
    int ka=0,kb=0;
    for(int g=0;g<group;++g) { ka+=p.m*group_k(p,g); kb+=p.n*group_k(p,g); }
    int k=group_k(p,group),k0=k/p.k1,tile=p.tile0*p.k1;
    const bool has_main = k0*p.k1 > p.tile0;
    double acc=0;
    int cursor=0;
    // The main loop consumes all but the final tile.
    // Short shapes use the tail alone.
    if(has_main) {
        do {
            for(int j=0;j<tile && cursor+j<k;++j)
                acc+=a[ka+(i/p.n)*k+cursor+j]*b[kb+(cursor+j)*p.n+i%p.n];
            cursor+=tile;
        } while(cursor+tile<k);
    }
    int tail_start=max(0,k-tile);
    for(int j=tail_start;j<k;++j)
        acc+=a[ka+(i/p.n)*k+j]*b[kb+j*p.n+i%p.n];
    out[group*p.m*p.n+i]=acc+c[group*p.m*p.n+i];
}
extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),int(p[4]),int(p[5]),int(p[6])};
    grouped<<<dim3((plan.m*plan.n+63)/64,plan.groups),64,0,stream>>>((const double*)x,(const double*)y,(const double*)z,(double*)output,plan);
    return int(hipGetLastError());
}
