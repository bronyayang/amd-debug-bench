extern "C" size_t bench_workspace_bytes(const int64_t* p) {
    int count = int(p[0]) * int(p[2]);
    return count * sizeof(double) + 2 * count * sizeof(int);
}

extern "C" int bench_launch(...) {
    ...
    double* projected = (double*)workspace;
    int* reverse = (int*)(projected + count);
    int* sorted = reverse + count;
    ...
}
