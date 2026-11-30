#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int segments, length, k, radix_bits; };

__global__ void select_top_k(const int* keys, int* out, Plan p) {
    int s = blockIdx.x;
    if(threadIdx.x) return;
    
    struct KeyIdx { int key; int idx; };
    
    KeyIdx top_k[256];
    int count = 0;
    
    for(int i = 0; i < p.length; ++i) {
        int key = keys[s * p.length + i];
        
        KeyIdx new_item = {key, i};
        
        if(count < p.k) {
            int pos = count;
            for(int j = count - 1; j >= 0; --j) {
                bool should_move = (top_k[j].key < key) || 
                                   (top_k[j].key == key && top_k[j].idx > i);
                if(should_move) {
                    top_k[j+1] = top_k[j];
                    pos = j;
                } else {
                    break;
                }
            }
            top_k[pos] = new_item;
            count++;
        } else {
            bool should_insert = (key > top_k[p.k-1].key) || 
                                 (key == top_k[p.k-1].key && i < top_k[p.k-1].idx);
            if(should_insert) {
                int pos = p.k - 1;
                for(int j = p.k - 2; j >= 0; --j) {
                    bool should_move = (top_k[j].key < key) || 
                                       (top_k[j].key == key && top_k[j].idx > i);
                    if(should_move) {
                        top_k[j+1] = top_k[j];
                        pos = j;
                    } else {
                        break;
                    }
                }
                top_k[pos] = new_item;
            }
        }
    }
    
    for(int i = 0; i < p.k; ++i) {
        if(i < count) {
            out[s * p.k + i] = top_k[i].idx;
        } else {
            out[s * p.k + i] = -1;
        }
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) { 
    return p[0] * 4;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3])};
    select_top_k<<<plan.segments, 64, 0, stream>>>((const int*)x, (int*)output, plan);
    return int(hipGetLastError());
}
