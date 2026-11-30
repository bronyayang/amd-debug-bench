extern "C" size_t bench_workspace_bytes(const int64_t*) { return 0; }
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* output,
                            void* workspace, const int64_t* p, hipStream_t stream) {
    dot_rows<<<int(p[0]),int(p[2]),0,stream>>>((const int*)x,(const int*)y,(int*)output,int(p[1]));
    return int(hipGetLastError());
}
