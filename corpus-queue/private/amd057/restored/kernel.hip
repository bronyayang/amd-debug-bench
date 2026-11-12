#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int rows,cols,stride,vector_width; };
__global__ void find_scale(const double* x,double* scales,Plan p) {
    __shared__ double partial[64];
    int row=blockIdx.x,lane=threadIdx.x; double a=0;
    int vectors=(p.cols+p.vector_width-1)/p.vector_width;
    for(int v=lane;v<vectors;v+=64)
        for(int j=0;j<p.vector_width;++j) {
            int col=v*p.vector_width+j;
            double value=col<p.cols ? x[row*p.stride+col] : 0;
            a=fmax(a,fabs(value));
        }
    partial[lane]=a; __syncthreads();
    for(int d=32;d;d/=2) { if(lane<d) partial[lane]=fmax(partial[lane],partial[lane+d]); __syncthreads(); }
    if(lane==0) scales[row]=partial[0]==0 ? 1 : partial[0]/127;
}
__global__ void quantize(const double* x,const double* scales,double* o,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.rows*(p.cols+1)) return;
    int row=i/(p.cols+1),col=i%(p.cols+1);
    o[i]=col==p.cols ? scales[row] : nearbyint(x[row*p.stride+col]/scales[row]);
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*8; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3])};
    find_scale<<<plan.rows,64,0,stream>>>((const double*)x,(double*)workspace,plan);
    quantize<<<(plan.rows*(plan.cols+1)+127)/128,128,0,stream>>>((const double*)x,(const double*)workspace,(double*)output,plan);
    return int(hipGetLastError());
}
