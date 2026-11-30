#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>

struct Plan { int segments, length, k, radix_bits; };

__global__ void select_top_k(const int* keys, int* out, Plan p) {
    int s = blockIdx.x;
    if(threadIdx.x) return;
    
    // For each segment, find the K largest keys with their indices
    // Use a simple approach: iterate through all elements, track top K
    
    struct KeyIdx { int key; int idx; };
    
    // We'll use a simple selection sort within the thread
    KeyIdx top_k[256]; // worst case: we might need to track many candidates
    int count = 0;
    
    for(int i = 0; i < p.length; ++i) {
        int key = keys[s * p.length + i];
        
        // Insert this (key, index) pair in the right position
        // We want descending by key, then ascending by index
        KeyIdx new_item = {key, i};
        
        if(count < p.k) {
            // We haven't filled K yet
            int pos = count;
            for(int j = count - 1; j >= 0; --j) {
                if(top_k[j].key > key || (top_k[j].key == key && top_k[j].idx < i)) {
                    top_k[j+1] = top_k[j];
                    pos = j;
                } else {
                    break;
                }
            }
            top_k[pos] = new_item;
            count++;
        } else if(key > top_k[p.k-1].key || (key == top_k[p.k-1].key && i < top_k[p.k-1].idx)) {
            // This element should be in top K
            int pos = p.k - 1;
            for(int j = p.k - 2; j >= 0; --j) {
                if(top_k[j].key > key || (top_k[j].key == key && top_k[j].idx < i)) {
                    top_k[j+1] = top_k[j];
                    pos = j;
                } else {
                    break;
                }
            }
            top_k[pos] = new_item;
        }
    }
    
    // Write output
    for(int i = 0; i < p.k; ++i) {
        if(i < count) {
            out[s * p.k + i] = top_k[i].idx;
        } else {
            out[s * p.k + i] = -1;
        }
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) { 
    return 0;  // No workspace needed for this algorithm
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3])};
    select_top_k<<<plan.segments, 64, 0, stream>>>((const int*)x, (int*)output, plan);
    return int(hipGetLastError());
}
