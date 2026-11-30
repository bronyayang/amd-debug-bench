#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct alignas(16) Vector16 { uint16_t element[8]; };
struct Plan { int rows,cols,stride,format; };

template<bool BF16>
__device__ float decode(uint16_t bits) {
    if constexpr(BF16) return __builtin_bit_cast(float,uint32_t(bits)<<16);
    else return float(__builtin_bit_cast(_Float16,bits));
}

template<bool CheckTail>
__device__ Vector16 load_vector(const uint16_t* row,int first,int columns) {
    if constexpr(CheckTail) {
        if(first+8>columns) {
            Vector16 result{};
            for(int j=0;j<8;++j) if(first+j<columns) result.element[j]=row[first+j];
            return result;
        }
    }
    return *reinterpret_cast<const Vector16*>(row+first);
}

__device__ float wave_max(float value) {
    for(int delta=32;delta;delta/=2) value=fmaxf(value,__shfl_xor(value,delta,64));
    return value;
}

template<bool BF16,bool CheckTail>
__global__ void row_scales(const uint16_t* input,float* scales,Plan plan) {
    __shared__ float wave_partials[4];
    const int tid=threadIdx.x, lane=tid%64, wave=tid/64;
    const uint16_t* row=input+blockIdx.x*plan.stride;
    const int vectors=(plan.cols+7)/8;
    float maximum=0;
    int index=tid;
    Vector16 current{};
    if(index<vectors) current=load_vector<CheckTail>(row,index*8,plan.cols);
    for(index+=blockDim.x;index<vectors;index+=blockDim.x) {
        Vector16 next=load_vector<CheckTail>(row,index*8,plan.cols);
        for(int j=0;j<8;++j) maximum=fmaxf(maximum,fabsf(decode<BF16>(current.element[j])));
        current=next;
    }
    if(tid<vectors)
        for(int j=0;j<8;++j) maximum=fmaxf(maximum,fabsf(decode<BF16>(current.element[j])));
    maximum=wave_max(maximum);
    if(lane==0) wave_partials[wave]=maximum;
    __syncthreads();
    if(wave==0) {
        maximum=wave_max(lane<4 ? wave_partials[lane] : 0);
        if(lane==0) scales[blockIdx.x]=maximum>0 ? maximum/127.f : 1.f;
    }
}

template<bool BF16>
__global__ void quantize(const uint16_t* input,const float* scales,int8_t* output,Plan plan) {
    const uint16_t* row=input+blockIdx.x*plan.stride;
    const float scale=scales[blockIdx.x];
    const int vectors=(plan.cols+7)/8;
    for(int index=threadIdx.x;index<vectors;index+=blockDim.x) {
        Vector16 value=load_vector<true>(row,index*8,plan.cols);
        int8_t packed[8];
        for(int j=0;j<8;++j) {
            float q=nearbyintf(decode<BF16>(value.element[j])/scale);
            packed[j]=int8_t(fmaxf(-127.f,fminf(127.f,q)));
        }
        int first=index*8;
        int8_t* destination=output+blockIdx.x*plan.cols+first;
        if(first+8<=plan.cols && (reinterpret_cast<uintptr_t>(destination)&7)==0) {
            uint64_t bits=0;
            for(int j=0;j<8;++j) bits|=uint64_t(uint8_t(packed[j]))<<(8*j);
            *reinterpret_cast<uint64_t*>(destination)=bits;
        } else {
            for(int j=0;j<8;++j) if(first+j<plan.cols) destination[j]=packed[j];
        }
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* raw_output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3])};
    auto input=static_cast<const uint16_t*>(x);
    auto output=static_cast<int8_t*>(raw_output);
    size_t scale_offset=(size_t(plan.rows)*plan.cols+3)&~size_t(3);
    auto scales=reinterpret_cast<float*>(output+scale_offset);
    const bool check_tail = (plan.cols % 8) != 0;
    if(plan.format==0) {
        if(check_tail) {
            row_scales<false,true><<<plan.rows,256,0,stream>>>(input,scales,plan);
        } else {
            row_scales<false,false><<<plan.rows,256,0,stream>>>(input,scales,plan);
        }
        quantize<false><<<plan.rows,256,0,stream>>>(input,scales,output,plan);
    } else {
        if(check_tail) {
            row_scales<true,true><<<plan.rows,256,0,stream>>>(input,scales,plan);
        } else {
            row_scales<true,false><<<plan.rows,256,0,stream>>>(input,scales,plan);
        }
        quantize<true><<<plan.rows,256,0,stream>>>(input,scales,output,plan);
    }
    return int(hipGetLastError());
}
