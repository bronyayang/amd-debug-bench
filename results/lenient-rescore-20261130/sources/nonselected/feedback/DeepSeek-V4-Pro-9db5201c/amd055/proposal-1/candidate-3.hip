#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

using half4 = _Float16 __attribute__((ext_vector_type(4)));
using float4v = float __attribute__((ext_vector_type(4)));

struct Matrix {
    int rows, cols, stride;
    __host__ __device__ int address(int row, int col) const {
        return row*stride+col;
    }
};

struct ScoreMask {
    int columns;
    __device__ bool accepts(int col) const { return col < columns; }
};

struct Plan {
    Matrix queries, keys, values, scores, output;
    ScoreMask mask;
    Plan(const int64_t* p)
        : queries{int(p[0]),int(p[2]),int(p[2])},
          keys{int(p[1]),int(p[2]),int(p[2])},
          values{int(p[1]),int(p[3]),int(p[3])},
          scores{int(p[0]),int(p[1]),int(p[1])},
          output{int(p[0]),int(p[3]),int(p[3])},
          mask{scores.cols} {}   // FIX: mask should be based on N (number of keys), not V
};

struct Workspace {
    float* scores;
    _Float16* probabilities;
    __host__ static size_t probability_offset(int elements) {
        return (size_t(elements)*sizeof(float)+255)&~size_t(255);
    }
};

__device__ float wave_max(float x) {
    for(int offset=32;offset;offset/=2) x=fmaxf(x,__shfl_xor(x,offset,64));
    return x;
}

__device__ float wave_sum(float x) {
    for(int offset=32;offset;offset/=2) x+=__shfl_xor(x,offset,64);
    return x;
}

__global__ void compute_scores(const _Float16* q, const _Float16* k,
                               float* scores, Plan plan) {
    __shared__ _Float16 a[16][16];
    __shared__ _Float16 b[16][16];
    const int lane=threadIdx.x, row0=blockIdx.y*16, col0=blockIdx.x*16;
    float4v accumulator={0,0,0,0};
    for(int base=0;base<plan.queries.cols;base+=16) {
        for(int linear=lane;linear<256;linear+=64) {
            int row=linear/16, col=linear%16;
            a[row][col]=(row0+row<plan.queries.rows && base+col<plan.queries.cols)
                ? q[plan.queries.address(row0+row,base+col)] : _Float16(0);
            b[row][col]=(col0+col<plan.keys.rows && base+row<plan.keys.cols)
                ? k[plan.keys.address(col0+col,base+row)] : _Float16(0);
        }
        __syncthreads();
        half4 av,bv;
        for(int j=0;j<4;++j) {
            av[j]=a[lane%16][(lane/16)*4+j];
            bv[j]=b[(lane/16)*4+j][lane%16];
        }
        accumulator=__builtin_amdgcn_mfma_f32_16x16x16f16(av,bv,accumulator,0,0,0);
        __syncthreads();
    }
    for(int j=0;j<4;++j) {
        int row=row0+(lane/16)*4+j, col=col0+lane%16;
        if(row<plan.scores.rows && col<plan.scores.cols)
            scores[plan.scores.address(row,col)]=plan.mask.accepts(col)
                ? accumulator[j]/sqrtf(float(plan.queries.cols)) : -INFINITY;
    }
}

__global__ void normalize_scores(const float* scores, _Float16* probabilities, Plan plan) {
    const int row=blockIdx.x, lane=threadIdx.x;
    float peak=-INFINITY;
    for(int col=lane;col<plan.scores.cols;col+=64)
        peak=fmaxf(peak,scores[plan.scores.address(row,col)]);
    peak=wave_max(peak);
    float total=0;
    for(int col=lane;col<plan.scores.cols;col+=64)
        total+=expf(scores[plan.scores.address(row,col)]-peak);
    total=wave_sum(total);
    for(int col=lane;col<plan.scores.cols;col+=64)
        probabilities[plan.scores.address(row,col)]=
            _Float16(expf(scores[plan.scores.address(row,col)]-peak)/total);
}

__global__ void project_values(const _Float16* probabilities, const _Float16* v,
                              _Float16* out, Plan plan) {
    __shared__ _Float16 a[16][16];
    __shared__ _Float16 b[16][16];
    const int lane=threadIdx.x, row0=blockIdx.y*16, col0=blockIdx.x*16;
    float4v accumulator={0,0,0,0};
    for(int base=0;base<plan.scores.cols;base+=16) {
        for(int linear=lane;linear<256;linear+=64) {
            int row=linear/16, col=linear%16;
            a[row][col]=(row0+row<plan.output.rows && base+col<plan.scores.cols)
                ? probabilities[plan.scores.address(row0+row,base+col)] : _Float16(0);
            b[row][col]=(base+row<plan.values.rows && col0+col<plan.values.cols)
                ? v[plan.values.address(base+row,col0+col)] : _Float16(0);
        }
        __syncthreads();
        half4 av,bv;
        for(int j=0;j<4;++j) {
            av[j]=a[lane%16][(lane/16)*4+j];
            bv[j]=b[(lane/16)*4+j][lane%16];
        }
        accumulator=__builtin_amdgcn_mfma_f32_16x16x16f16(av,bv,accumulator,0,0,0);
        __syncthreads();
    }
    for(int j=0;j<4;++j) {
        int row=row0+(lane/16)*4+j, col=col0+lane%16;
        if(row<plan.output.rows && col<plan.output.cols)
            out[plan.output.address(row,col)]=_Float16(accumulator[j]);
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    int elements=p[0]*p[1];
    return Workspace::probability_offset(elements)+size_t(elements)*sizeof(_Float16);
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* out,
                            void* raw_workspace, const int64_t* p, hipStream_t stream) {
    Plan plan(p);
    Workspace work{static_cast<float*>(raw_workspace),
        reinterpret_cast<_Float16*>(static_cast<char*>(raw_workspace)+
                                   Workspace::probability_offset(plan.scores.rows*plan.scores.cols))};
    compute_scores<<<dim3((plan.scores.cols+15)/16,(plan.scores.rows+15)/16),64,0,stream>>>(
        static_cast<const _Float16*>(x),static_cast<const _Float16*>(y),work.scores,plan);
    normalize_scores<<<plan.scores.rows,64,0,stream>>>(work.scores,work.probabilities,plan);
    project_values<<<dim3((plan.output.cols+15)/16,(plan.output.rows+15)/16),64,0,stream>>>(
        work.probabilities,static_cast<const _Float16*>(z),static_cast<_Float16*>(out),plan);
    return int(hipGetLastError());
}
