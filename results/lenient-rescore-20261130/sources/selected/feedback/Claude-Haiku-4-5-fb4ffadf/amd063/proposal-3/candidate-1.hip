#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


__device__ int wave_sum(int value) {
    value+=__shfl_xor(value,1,64);
    value+=__shfl_xor(value,2,64);
    value+=__builtin_amdgcn_mov_dpp(value,0x114,0xf,0xf,true);
    value+=__builtin_amdgcn_mov_dpp(value,0x118,0xf,0xf,true);
    value+=__shfl_xor(value,16,64);
    value+=__shfl_xor(value,32,64);
    return value;
}

__global__ void dot_rows(const int* x,const int* y,int* out,int cols) {
    __shared__ int wave_partials[16];
    int t=threadIdx.x,row=blockIdx.x,lane=t%64,wave=t/64;
    int sum=0;
    for(int j=t;j<cols;j+=blockDim.x) sum+=x[row*cols+j]*y[j];
    if(blockDim.x<64) {
        for(int delta=blockDim.x/2;delta;delta/=2) sum+=__shfl_xor(sum,delta,blockDim.x);
        if(t==0) out[row]=sum;
        return;
    }
    sum=wave_sum(sum);
    if(lane==0) wave_partials[wave]=sum;
    __syncthreads();
    if(wave==0) {
        int num_waves=int(blockDim.x/64);
        int v=lane<num_waves ? wave_partials[lane] : 0;
        // Reduce across the valid wave partials using shuffle
        for(int delta=1;delta<num_waves;delta<<=1) {
            int shuf_v=__shfl_xor(v,delta,64);
            if(lane<num_waves && (lane^delta)<num_waves) v+=shuf_v;
        }
        if(lane==0) out[row]=v;
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    dot_rows<<<int(p[0]),int(p[2]),0,stream>>>((const int*)x,(const int*)y,(int*)output,int(p[1]));
    return int(hipGetLastError());
}
