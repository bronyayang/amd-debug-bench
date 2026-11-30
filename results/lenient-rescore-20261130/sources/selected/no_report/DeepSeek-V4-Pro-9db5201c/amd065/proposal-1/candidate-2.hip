#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int queries,keys,width; int64_t row_stride; bool buffer; };

__device__ double key_load(const double* key,int row,int col,Plan p) {
    int64_t offset=row*p.row_stride+col*int64_t(sizeof(double));
    if(!p.buffer) return *(const double*)((const char*)key+offset);
    auto resource=__builtin_amdgcn_make_buffer_rsrc(const_cast<double*>(key),0,0x7fffffff,0x00020000);
    auto bits=__builtin_amdgcn_raw_buffer_load_b64(resource,uint32_t(offset),0,0);
    return __builtin_bit_cast(double,bits);
}

__global__ void score_rows(const double* qv,const double* key,double* scores,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.queries*p.keys) return;
    double dot=0;
    for(int d=0;d<p.width;++d) dot+=qv[(i/p.keys)*p.width+d]*key_load(key,i%p.keys,d,p);
    scores[i]=dot/sqrt(double(p.width));
}

__global__ void finish(const double* qv,const double* scores,double* out,Plan p) {
    int i=blockIdx.x*blockDim.x+threadIdx.x;
    if(i>=p.queries*p.width) return;
    int r=i/p.width,d=i%p.width;double maximum=-INFINITY,sum=0,value=0;
    for(int j=0;j<p.keys;++j) maximum=fmax(maximum,scores[r*p.keys+j]);
    for(int j=0;j<p.keys;++j) {
        double e=exp(scores[r*p.keys+j]-maximum);sum+=e;
        value+=e*qv[p.queries*p.width+j*p.width+d];
    }
    out[i]=value/sum;
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) { return p[0]*p[1]*8; }

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    // Use the physical row stride to check if the entire key tensor fits
    // within the raw buffer load limit (0x7FFFFFFF bytes).
    int64_t max_byte_offset = (p[1]-1) * p[3] + (p[2]-1) * 8;
    bool buffer = (max_byte_offset <= 0x7FFFFFFFLL);
    Plan plan{int(p[0]),int(p[1]),int(p[2]),p[3], buffer};
    score_rows<<<(plan.queries*plan.keys+63)/64,64,0,stream>>>((const double*)x,(const double*)y,(double*)workspace,plan);
    finish<<<(plan.queries*plan.width+63)/64,64,0,stream>>>((const double*)x,(const double*)workspace,(double*)output,plan);
    return int(hipGetLastError());
}
