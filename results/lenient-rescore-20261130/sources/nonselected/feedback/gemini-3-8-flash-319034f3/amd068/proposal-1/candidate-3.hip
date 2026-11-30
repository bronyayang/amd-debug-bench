extern "C" size_t bench_workspace_bytes(const int64_t* p);
extern "C" int bench_launch(const void* x, const void* y, const void* z, void* out, void* workspace, const int64_t* p, hipStream_t stream);
