#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int batch,seq,heads,groups,width; int64_t row_stride,head_stride; };
__global__ void reorder(const double* query,const double* scale,double* packed,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    int count=p.batch*p.heads*p.seq*p.groups*p.width;
    if(i>=count) return;
    int d=i%p.width;
    int g=(i/p.width)%p.groups;
    int s=(i/p.width/p.groups)%p.seq;
    int h=(i/p.width/p.groups/p.seq)%p.heads;
    int b=i/p.width/p.groups/p.seq/p.heads;
    int64_t address=(int64_t)(b*p.seq+s)*p.row_stride+(int64_t)(h*p.groups+g)*p.head_stride+d;
    packed[i]=query[address]*scale[(int64_t)(b*p.seq+s)*p.heads*p.groups+h*p.groups+g];
}
__global__ void reduce_groups(const double* packed,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    int count=p.batch*p.heads*p.seq*p.width;
    if(i>=count) return;
    int d=i%p.width;
    int s=(i/p.width)%p.seq;
    int h=(i/p.width/p.seq)%p.heads;
    int b=i/p.width/p.seq/p.heads;
    double sum=0;
    for(int g=0;g<p.groups;++g) {
        int packed_idx=((b*p.seq+s)*p.heads+h)*p.groups*p.width*p.width+(g*p.width+d);
        sum+=packed[packed_idx];
    }
    out[i]=sum;
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*p[1]*p[2]*p[3]*p[4]*8; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),int(p[4]),p[5],p[6]};
    int count=plan.batch*plan.seq*plan.heads*plan.groups*plan.width;
    reorder<<<(count+127)/128,128,0,stream>>>((const double*)x,(const double*)y,(double*)workspace,plan);
    reduce_groups<<<(count/plan.groups+127)/128,128,0,stream>>>((const double*)workspace,(double*)output,plan);
    return int(hipGetLastError());
}
