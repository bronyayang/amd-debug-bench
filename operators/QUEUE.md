# Queue operator tasks

The current packages are in `packages/mi250-native/`. amd055, amd057 and amd059
have [native-precision revisions](NATIVE.md) under the same IDs. The earlier
`corpus-queue/` and `packages/mi250-queue/` preserve their original FP64 versions;
reproduce those historical versions with their archived sources.

Eighteen authored HIP tasks implement entries from the preserved research queue.
For each task, the contract defines the complete mathematical operation and
physical storage. Only `kernel.hip` is editable. The operator ABI exposes the
workspace size query and the host launcher, including all device stages.

| Task | Queue ID | Repair scope | Operation |
|---|---|---|---|
| amd055 | L2-01 | L2 | Compute softmax(Q K^T / sqrt(D)) V. |
| amd056 | L2-02 | L2 | Compute attention with additive bias using online softmax; return output and logsumexp. |
| amd057 | L2-04 | L2 | Compute dynamic row scales and signed INT8 quantization using round-to-nearest-even. |
| amd058 | L2-05 | L2 | Compute model-sensitive RMSNorm with a BF16 normalized intermediate and FP32 gamma product. |
| amd059 | L2-06 | L2 | Compute a group of GEMMs with a residual epilogue and configurable K0/K1 tiling. |
| amd060 | L2-07 | L2 | Add a residual, apply RMSNorm and gamma, then pack two signed four-bit integers per byte. |
| amd061 | L2-08 | L2 | Reorder grouped query vectors and scales, then sum scaled groups in head-major order. |
| amd062 | L2-09 | L2 | Compute row normalization from split first and second moments. |
| amd063 | L2-10 | L2 | Compute one integer dot product per row with one- or multi-wave block reductions. |
| amd064 | L2-12 | L2 | Compute GEMM with blockwise activation scales through direct or materialized dequantization. |
| amd065 | L3-01 | L3 | Compute attention over keys stored with a potentially large physical row stride. |
| amd066 | L3-07 | L3 | Compute split-K GEMM followed by elementwise multiply and residual addition. |
| amd067 | L3-08 | L3 | Build stable expert counts, tile-aligned segment ends, and route-to-sorted-row mappings. |
| amd068 | L3-10 | L3 | Return indices of the largest K unsigned-byte keys in each segment. |
| amd069 | L3-11 | L3 | Compute full attention gradients dQ, dK, dV using saved O and a separately strided dO. |
| amd070 | L3-12 | L3 | Compute paged attention for contiguous, interleaved K/V, or padded page layouts. |
| amd071 | L3-17 | L3 | Compute split-KV attention output and logsumexp, including empty partitions. |
| amd072 | L3-18 | L3 | Sort weighted expert routes, compute expert outputs, and scatter-sum them back to tokens. |

These levels classify repair scope independently of model success. The tasks
have four visible and six hidden configurations each; repeated configurations
are tests, not additional benchmark tasks. Source scopes and adaptations are
in [the implementation record](../research/queue-implementation-20261112/README.md)
and [the provenance manifest](queue-provenance.json).

## Evaluation changes

Softmax, RMSNorm and normalization contracts specify per-element absolute and
relative tolerances. These apply identically to all candidate repairs. NaNs never
pass; fully masked attention rows explicitly allow negative-infinity LSE. The
existing `exact_output` report field indicates that the contract's declared
comparison passed; `comparison_tolerance` makes the numerical rule explicit.

amd060 deliberately overwrites the end of its packed-byte workspace. Construction
validation allows that declared faulty-workspace symptom while healthy/restored
versions and model repairs must preserve every guard. It is repeated five times
by the model evaluator because cross-row output corruption may vary with ordering.
The existing amd054 scan also retains five model-evaluation repeats.

amd065 materializes the physical key allocation on the GPU, including spans
above 2 GiB. The independent CPU reference receives only logical values. The
runtime checks the entire physical input allocation for changes and reports
`physical_input_bytes`. Budget at least 12 GiB of free GPU memory for validation;
no allocation exceeds the 4 GiB case bound.

The model parser accepts the operator ABI (`bench_launch` and
`bench_workspace_bytes`) as well as the original `candidate_kernel` ABI. Existing
model feedback, hidden scoring, compilation timeouts and workspace guards apply.

## Reproduction

Build the operator set with explicit IDs; the default `bench.py build` remains
the original 48 kernels. Example for the new queue only:

```bash
python3 bench.py build --root my-queue --cases amd055,amd056,amd057,amd058,amd059,amd060,amd061,amd062,amd063,amd064,amd065,amd066,amd067,amd068,amd069,amd070,amd071,amd072
python3 bench.py validate --root my-queue --run my-mi250 --repeats 5
python3 bench.py pack --root my-queue --run my-mi250 --destination packages/my-queue
```

Use a fresh compile cache after changing ROCm or library headers. The environment
and source archives are required to reproduce the installed hipCUB/rocPRIM task.
