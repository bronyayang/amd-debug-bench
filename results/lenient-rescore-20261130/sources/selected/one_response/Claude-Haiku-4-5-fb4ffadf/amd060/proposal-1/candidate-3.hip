#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int rows,cols,tile,packed_stride; };
__global__ void fused(const double* x,const double* residual,const double* gamma,unsigned char* packed,Plan p) {
    int row=blockIdx.x; double sum=0;
    for(int j=0;j<p.cols;++j) { double v=x[row*p.cols+j]+residual[row*p.cols+j]; sum+=v*v; }
    double inv=1/sqrt(sum/p.cols+1.0/65536);
    int bytes_per_row = (p.cols + 1) / 2;
    for(int byte=threadIdx.x;byte<bytes_per_row;byte+=blockDim.x) {
        unsigned char bits=0;
        for(int half=0;half<2;++half) {
            int j=2*byte+half; double value=0;
            if(j<p.cols) value=(x[row*p.cols+j]+residual[row*p.cols+j])*inv*gamma[j];
            int q=int(nearbyint(fmin(7.,fmax(-7.,value))));
            bits|=(q&15)<<(4*half);
        }
        packed[row*p.packed_stride+byte]=bits;
    }
}
__global__ void export_bytes(const unsigned char* packed,double* out,int count) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i<count) out[i]=packed[i];
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*((p[1]+1)/2); }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    int bytes_per_row = (int(p[1]) + 1) / 2;
    Plan plan{int(p[0]),int(p[1]),int(p[2]),bytes_per_row};
    fused<<<plan.rows,64,0,stream>>>((const double*)x,(const double*)y,(const double*)z,(unsigned char*)workspace,plan);
    int count=plan.rows*bytes_per_row;
    export_bytes<<<(count+127)/128,128,0,stream>>>((const unsigned char*)workspace,(double*)output,count);
    return int(hipGetLastError());
}
