#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


__device__ float round_bf16(float value) {
    uint32_t b=__builtin_bit_cast(uint32_t,value);
    b=(b+0x7fff+((b>>16)&1))&0xffff0000;
    return __builtin_bit_cast(float,b);
}
__global__ void inverse_rms(const double* x,double* inv,int rows,int cols,double epsilon) {
    int r=blockIdx.x*blockDim.x+threadIdx.x;
    if(r>=rows) return;
    double sum=0;
    for(int j=0;j<cols;++j) sum+=x[r*cols+j]*x[r*cols+j];
    inv[r]=1/sqrt(sum/cols+epsilon);
}
__global__ void apply(const double* x,const double* gamma,const double* inv,double* out,int rows,int cols) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=rows*cols) return;
    float normalized=round_bf16(float(x[i]*inv[i/cols]));
    float product=normalized*float(gamma[i%cols]);
    out[i]=round_bf16(product);
}
extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*8; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    int rows=p[0],cols=p[1];
    inverse_rms<<<(rows+63)/64,64,0,stream>>>((const double*)x,(double*)workspace,rows,cols,double(p[2])/65536);
    apply<<<(rows*cols+127)/128,128,0,stream>>>((const double*)x,(const double*)y,(const double*)workspace,(double*)output,rows,cols);
    return int(hipGetLastError());
}
