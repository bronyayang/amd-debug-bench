#include <hip/hip_runtime.h>
#include <stdint.h>

using short4v = short __attribute__((ext_vector_type(4)));
using float4v = float __attribute__((ext_vector_type(4)));

struct Plan { int groups,m,n,k0,k1,tile0,delta; };
struct Descriptor {
    int k0,k1;
    size_t a_offset,b_offset;
    __device__ int length() const { return k0*k1; }
};

__device__ Descriptor describe(Plan plan,int group) {
    Descriptor result{plan.k0+(group%2)*plan.delta,plan.k1,0,0};
    for(int g=0;g<group;++g) {
        int k=(plan.k0+(g%2)*plan.delta)*plan.k1;
        result.a_offset+=size_t(plan.m)*k;
        result.b_offset+=size_t(plan.n)*k;
    }
    return result;
}

__device__ void load_stage(const uint16_t* a,const uint16_t* b,
                           uint16_t* a_shared,uint16_t* b_shared,
                           int first,int row0,int col0,int tile,
                           Plan plan,Descriptor descriptor) {
    int k=descriptor.length();
    for(int linear=threadIdx.x;linear<16*tile;linear+=64) {
        int row=linear/tile, col=linear%tile;
        a_shared[linear]=(row0+row<plan.m && first+col<k)
            ? a[descriptor.a_offset+(row0+row)*k+first+col] : uint16_t(0);
    }
    for(int linear=threadIdx.x;linear<tile*16;linear+=64) {
        int row=linear/16, col=linear%16;
        b_shared[linear]=(first+row<k && col0+col<plan.n)
            ? b[descriptor.b_offset+(first+row)*plan.n+col0+col] : uint16_t(0);
    }
}

__device__ float4v compute_stage(const uint16_t* a,const uint16_t* b,
                                int tile,int k_remaining,float4v accumulator) {
    int lane=threadIdx.x;
    int compute_k = min(tile, k_remaining);
    for(int base=0;base<compute_k;base+=16) {
        short4v av,bv;
        for(int j=0;j<4;++j) {
            int k=base+(lane/16)*4+j;
            av[j]=__builtin_bit_cast(short,a[(lane%16)*tile+k]);
            bv[j]=__builtin_bit_cast(short,b[k*16+lane%16]);
        }
        accumulator=__builtin_amdgcn_mfma_f32_16x16x16bf16_1k(av,bv,accumulator,0,0,0);
    }
    return accumulator;
}

__global__ void grouped_gemm(const uint16_t* a,const uint16_t* b,
                            const float* residual,float* out,Plan plan) {
    __shared__ uint16_t a_tiles[2][16*128];
    __shared__ uint16_t b_tiles[2][128*16];
    const int group=blockIdx.z, row0=blockIdx.y*16, col0=blockIdx.x*16;
    const Descriptor descriptor=describe(plan,group);
    const int tile=plan.tile0*plan.k1;
    const int k=descriptor.length();
    const bool main_loop = k > tile;
    int slot=0;
    float4v accumulator={0,0,0,0};
    load_stage(a,b,a_tiles[slot],b_tiles[slot],0,row0,col0,tile,plan,descriptor);
    __syncthreads();
    if(main_loop) {
        int cursor=0;
        do {
            const int next=1-slot;
            load_stage(a,b,a_tiles[next],b_tiles[next],cursor+tile,row0,col0,tile,plan,descriptor);
            accumulator=compute_stage(a_tiles[slot],b_tiles[slot],tile,tile,accumulator);
            __syncthreads();
            slot=next;
            cursor+=tile;
        } while(cursor+tile<k);
    }
    // The tail is reloaded because short groups can have less than one full tile.
    __syncthreads();
    int tail_start = max(0, k-tile);
    load_stage(a,b,a_tiles[slot],b_tiles[slot],tail_start,row0,col0,tile,plan,descriptor);
    __syncthreads();
    int tail_k = k - tail_start;
    accumulator=compute_stage(a_tiles[slot],b_tiles[slot],tile,tail_k,accumulator);
    const int lane=threadIdx.x;
    for(int j=0;j<4;++j) {
        int row=row0+(lane/16)*4+j,col=col0+lane%16;
        if(row<plan.m && col<plan.n) {
            int index=(group*plan.m+row)*plan.n+col;
            out[index]=accumulator[j]+residual[index];
        }
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]),int(p[1]),int(p[2]),int(p[3]),int(p[4]),int(p[5]),int(p[6])};
    grouped_gemm<<<dim3((plan.n+15)/16,(plan.m+15)/16,plan.groups),64,0,stream>>>(
        static_cast<const uint16_t*>(x),static_cast<const uint16_t*>(y),
        static_cast<const float*>(z),static_cast<float*>(output),plan);
    return int(hipGetLastError());
}
