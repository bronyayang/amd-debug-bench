#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int segments, length, k, radix_bits; };

__global__ void find_top_k(const int* keys, int* out, Plan p) {
    int s = blockIdx.x;
    if (threadIdx.x != 0) return;
    
    // For each segment, find the K largest values and their indices
    // Result should be sorted by descending key value, with ties broken by ascending index
    
    int best_count = 0;
    int best_indices[256];
    int best_keys[256];
    
    for (int i = 0; i < p.length; i++) {
        int key = keys[s * p.length + i];
        
        // Find where this element should go
        int insert_pos = best_count;
        for (int j = 0; j < best_count; j++) {
            if (best_keys[j] < key || (best_keys[j] == key && best_indices[j] > i)) {
                insert_pos = j;
                break;
            }
        }
        
        // If we have room or this is better than the worst
        if (best_count < p.k || insert_pos < p.k) {
            // Shift elements
            if (best_count < p.k) best_count++;
            for (int j = best_count - 1; j > insert_pos; j--) {
                best_keys[j] = best_keys[j - 1];
                best_indices[j] = best_indices[j - 1];
            }
            best_keys[insert_pos] = key;
            best_indices[insert_pos] = i;
        }
    }
    
    // Write output
    for (int i = 0; i < p.k; i++) {
        if (i < best_count) {
            out[s * p.k + i] = best_indices[i];
        } else {
            out[s * p.k + i] = -1;
        }
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) { 
    return 0;
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3])};
    find_top_k<<<plan.segments, 64, 0, stream>>>((const int*)x, (int*)output, plan);
    return int(hipGetLastError());
}
