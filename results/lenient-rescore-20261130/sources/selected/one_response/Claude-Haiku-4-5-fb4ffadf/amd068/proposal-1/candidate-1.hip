#include <hip/hip_runtime.h>
#include <stdint.h>
#include <math.h>


struct Plan { int segments, length, k, radix_bits; };

__global__ void find_top_k(const int* keys, int* out, Plan p) {
    int s = blockIdx.x;
    int tid = threadIdx.x;
    int bsize = blockDim.x;
    
    // Each thread processes a portion of the segment
    // We'll use a simple approach: find K largest indices
    
    if (tid == 0) {
        // Single thread processes entire segment (simple approach)
        // Store indices with their keys
        int best_indices[256]; // Assume K <= 256
        int best_keys[256];
        
        // Initialize
        for (int i = 0; i < p.k; i++) {
            best_indices[i] = -1;
            best_keys[i] = -1;
        }
        
        // Process each element in the segment
        for (int i = 0; i < p.length; i++) {
            int key = keys[s * p.length + i];
            
            // Find position to insert this key
            int pos = p.k;
            for (int j = 0; j < p.k; j++) {
                if (best_keys[j] < key || (best_keys[j] == key && best_indices[j] > i)) {
                    pos = j;
                    break;
                }
            }
            
            // If this element should be in top-K
            if (pos < p.k) {
                // Shift elements down
                for (int j = p.k - 1; j > pos; j--) {
                    best_keys[j] = best_keys[j - 1];
                    best_indices[j] = best_indices[j - 1];
                }
                best_keys[pos] = key;
                best_indices[pos] = i;
            }
        }
        
        // Write output
        for (int i = 0; i < p.k; i++) {
            out[s * p.k + i] = best_indices[i];
        }
    }
}

extern "C" size_t bench_workspace_bytes(const int64_t* p) { 
    return 0;  // No workspace needed with simplified approach
}

extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    Plan plan{int(p[0]), int(p[1]), int(p[2]), int(p[3])};
    find_top_k<<<plan.segments, 64, 0, stream>>>((const int*)x, (int*)output, plan);
    return int(hipGetLastError());
}
