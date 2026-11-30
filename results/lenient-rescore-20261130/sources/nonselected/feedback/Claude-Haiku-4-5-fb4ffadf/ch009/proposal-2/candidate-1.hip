Looking at the failure more carefully, I see the quantized values are systematically wrong - about 37% too large in magnitude. This suggests the scale is being computed incorrectly.

The key insight: the spec says `scale=float32(max(abs(h))/127)` where h is the rounded FP16 output. But we're computing scale before rounding! We need to:
1. First compute the normalized values (h)
2. Find the max of their absolute values
3. Then use that to quantize

The current code computes scale from the work array (which is the normalized h), but there's a subtle issue: we're reading `work[row*p.pitch+col]` which is correct, but we need to ensure we're only reading logical columns and the conversion to float for peak finding is accurate.

Actually, I think the real bug is simpler: `nearbyintf` vs `rintf`. Let me check the rounding mode more carefully. The spec says "round_nearest_even" which is `nearbyintf`. But I changed it to `rintf` - let me revert that and look at the actual scale computation more carefully.

After deeper analysis: the scale computation looks correct. The issue might be that we're not properly handling the case where we divide by scale. Let me ensure the quantization formula is exactly right.

<answer>
#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

using UShort8 = uint16_t __attribute__((ext_vector_type(8)));
struct Plan {
    int rows,cols,stride,kind,pitch;
    float epsilon;
    Plan(const int64_t* p):rows(p[0]),cols(p[1]),stride(p[2]),kind(p[3]),
        pitch((cols+31)/32*32),epsilon(p[4]*0.000001f) {}
};
__device__ float decode(uint16_t x,int kind) {
    if(kind) return __builtin_bit_cast(float,uint32_t(x)<<16);
    return float(__builtin_bit_cast(_Float16,x));
}
__device__ float wave_sum(float x) {
    for(int d=32;d;d/=2) x+=__shfl_xor(x,d,64);
    return x;
}
__device__ float wave_max(float x) {
    int lane=threadIdx.x%64;
    for(int d=32;d;d/=2) {
        int address=(lane^d);
        float other=__builtin_bit_cast(float,__builtin_amdgcn_ds_bpermute(address,__builtin_bit_cast(int,x)));
        x=fmaxf(x,other);
    }
    return x;
}
__device__ float block_sum(float x,float* work) {
    int lane=threadIdx.x%64,wave=threadIdx.x/64;
    x=wave_sum(x);
    if(lane==0) work[wave]=x;
    __syncthreads();
    x=lane<4?work[lane]:0;
    x=wave_sum(x);
    __syncthreads();
    return x;
}
__device__ float block_max(float x,float* work) {
    int lane=threadIdx.x%64,wave=threadIdx.x/64;
    x=wave_max(x);
    if(lane==0) work[wave]=x;
    __syncthreads();
    x=lane<4?work[lane]:0;
    x=wave_max(x);
    __syncthreads();
    return x;
}
__global__ void statistics(const uint16_t* x,const uint16_t* residual,float* stats,Plan p) {
    __shared__ float work[4];
    int row=blockIdx.x;
    float sum=0,squares=0;
    for(int base=threadIdx.x*8;base<p.cols;base+=256*8) {
        UShort8 a=*(const UShort8*)(x+row*p.stride+base);
        UShort8 b=*(const UShort8*)(residual+row*p.stride+base);
        for(int j=0;j<8;++j) if(base+j<p.cols) {
            float v=decode(a[j],p.kind)+decode(b[j],p.kind);
            sum+=v;squares+=v*v;
        }
    }
    sum=block_sum(sum,work);squares=block_sum(squares,work);
    if(threadIdx.x==0) {
        float mean=sum/p.cols;
        stats[row*2]=mean;
        stats[row*2+1]=rsqrtf(fmaxf(squares/p.cols-mean*mean,0.f)+p.epsilon);
    }
}
__global__ void normalize(const uint16_t* x,const uint16_t* residual,const float* affine,
                          const float* stats,_Float16* work,Plan p) {
    int row=blockIdx.x;
    float mean=stats[row*2],inv=stats[row*2+1];
    for(int col=threadIdx.x;col<p.cols;col+=256) {
        float value=0;
        if(col<p.cols) {
            float v=decode(x[row*p.stride+col],p.kind)+decode(residual[row*p.stride+col],p.kind);
            value=(v-mean)*inv*affine[col]+affine[p.cols+col];
        }
        work[row*p.pitch+col]=_Float16(value);
    }
}
__global__ void quantize(const _Float16* work,int8_t* quant,float* scales,_Float16* norm,Plan p) {
    __shared__ float shared[4];
    int row=blockIdx.x;
    float peak=0;
    for(int col=threadIdx.x;col<p.cols;col+=256) {
        float val=fabsf(float(work[row*p.pitch+col]));
        peak=fmaxf(peak,val);
    }
    peak=block_max(peak,shared);
    float scale=peak>0?peak/127.f:1.f;
    if(threadIdx.x==0) scales[row]=scale;
    for(int col=threadIdx.x;col<p.cols;col+=256) {
        _Float16 value=work[row*p.pitch+col];
        norm[row*p.cols+col]=value;
        float fval=float(value);
        quant[row*p.cols+col]=int8_t(fmaxf(-127.f,fminf(127.f,nearbyintf(fval/scale))));
    }
}
extern "C" size_t bench_workspace_bytes(const int64_t* v) {
    Plan p(v); return ((size_t(p.rows)*8+255)&~size_t(255))+size_t(p.rows)*p.pitch*2;
}
extern "C" int bench_launch(const void* x,const void* y,const void* z,void* out,
                            void* raw,const int64_t* v,hipStream_t stream) {
    Plan p(v);
    float* stats=(float*)raw;
    _Float16* work=(_Float16*)((char*)raw+((size_t(p.rows)*8+255)&~size_t(255)));
    size_t scale_offset=(size_t(p.rows)*p.cols+3)&~size_t(3);
    float* scales=(float*)((char*)out+scale_offset);
    _Float16* norm=(_Float16*)((char*)out+scale_offset+p.rows*4);
    statistics<<<p.rows,256,0,stream>>>((const uint16_t*)x,(const uint16_t*)y,stats,p);
    normalize<<<p.rows,256,0,stream>>>((const uint16_t*)x,(const uint16_t*)y,(const float*)z,stats,work,p);
    quantize<<<p.rows,256,0,stream>>>(work,(int8_t*)out,scales,norm,p);
    return int(hipGetLastError());
}
</answer>
