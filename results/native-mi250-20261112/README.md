# Native FP16/BF16 operator revision

Three existing tasks now use more realistic GPU implementations. The benchmark
still contains **72 tasks: 48 L1, 12 L2, 12 L3**. No extra task is counted for
changing precision or for adding test inputs. L1/L2/L3 describe repair scope;
model performance is evaluated separately.

The current [24 operator packages](../../packages/mi250-native) combine the
three upgraded tasks with 21 unchanged operators. [tasks-mi250.tar.gz](tasks-mi250.tar.gz)
contains their 120 agent-facing files. The original 48 packages remain in
`packages/mi250/`. `corpus-native/` is the current operator corpus.

| Task | Revised implementation | Source |
|---|---|---|
| amd055 | FP16 attention, two MFMA GEMMs, FP32 accumulation and wave softmax, LDS tiles and mask descriptors | CK #3564 |
| amd057 | FP16/BF16 vector input, four-wave scale reduction, INT8 output and separate FP32 scales | AITER #6677 |
| amd059 | BF16 MFMA grouped GEMM, FP32 residual/output, K0/K1 descriptors and alternating LDS buffers | CK #3466 |

These are authored HIP adaptations. The full upstream libraries are not rebuilt.
See [implementation details and scope](../../operators/NATIVE.md) and
[source provenance](../../research/native-implementation-20261112/provenance.json).

## Validation

Each revised task has four visible and six withheld configurations, five
repetitions, and healthy/faulty/restored versions: **450 selected operator
invocations**. All **300/300 healthy/restored invocations passed**. Faulty
versions failed on **90/150 invocations**, exactly matching the designated
triggering configurations; the remaining configurations intentionally conceal
the faults.

The largest healthy absolute errors in these scored configurations were
3.0517578125e-5 for attention and 5.7220458984375e-6 for grouped GEMM. Quantized
values and scales matched the reference exactly. These observations are within
the declared per-output tolerances; they are not bounds for arbitrary inputs.

Another **216 healthy invocations** tested 72 additional configurations across
dimensions, tile boundaries, both 16-bit input formats, longer vector loops and
zero rows. These are extra input checks, not additional tasks.

The real remote-worker protocol passed 72 operator invocations and four original
integer-kernel executions. Author-written checker challenges established:

- An attention repair that caps the mask at 96 keys passes all four visible
  configurations but fails the final check on larger withheld shapes.
- A different correct attention repair that removes the redundant score mask
  passes all ten configurations.
- Discarding an entire quantization tail and rounding the GEMM output to BF16
  are both rejected.
- Both unchanged evaluator paths still work through the updated dispatcher.

Disassembly of GPU code objects extracted from the **actual validated shared
objects** confirms `v_mfma_f32_16x16x16f16`,
`v_mfma_f32_16x16x16bf16_1k`, and `global_load_dwordx4` instructions.
This checks generated hardware operations; it is not a performance measurement.

The local suite has **63 passing tests**. No LLM repair experiment, model success
measurement, or throughput comparison was performed in this revision.

## Attempts and evidence selection

- a1: attention and quantization passed, 300 invocations. GEMM failed at compile
  time because an authored type alias collided with HIP's `short4`; no GEMM
  invocation ran. All compiler records remain available.
- a2: the renamed `short4v` GEMM passed all 150 invocations.
- a3: removed an unused FP64-era tolerance field from the attention/quantization
  definitions and revalidated their exact final definitions, 300 invocations.
  Source code, input values, contracts, and the per-output comparison rules did
  not change. The earlier worker/stress/ISA checks therefore cover the same
  executable kernels and scoring behavior; their original sources are retained.

Selected evidence is a3 for amd055/057 and a2 for amd059. Total construction
validation across attempts is **750 operator invocations**. The combined current
24-task cohort reuses the pinned validation of the other 21 tasks and contains
3,600 selected construction invocations; those 21 were not rerun in this batch.

`cohort.json` pins package, source, contract and definition hashes and every
selected validation origin. `artifact-audit.json` checks them against the saved
GPU reports. `native-validation.json`, `native-checks.json`, `native-stress.json`
and `native-isa.json` summarize the new results. Source and evidence archives
retain the earlier attempts, including failures.

## Environment and reproduction

MI250/gfx90a on cached node `smci250-ccs-aus-c20-23.cs-aus.dcgpu`, with one
visible GPU. Pinned image:
`sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d`.
Torch `2.9.1+rocm7.2.0.git7e1940d4`, HIP `7.2.26015-fc0010cf6a`.
`environment-details.json` includes the compiler and 384 backend-header hashes.
The native revisions have not been validated on MI355X.

The benchmark container was removed after collection. `cleanup.txt` records
no KFD processes and 0% GPU utilization at the final check. The isolated remote
workspace remains at `/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-native-20261112`.
Recheck current availability before reusing the node.

To rebuild the three revised tasks, use the commands in
[the native task guide](../../operators/NATIVE.md). To reconstruct the combined
package set, restore the earlier queue evidence and the new evidence:

```bash
tar -xzf results/queue-mi250-20261112/evidence.tar.gz corpus-queue/validation
tar -xzf results/queue-mi250-20261112/evidence-a4.tar.gz corpus-queue/validation
mkdir -p results/native-mi250-20261112/collected
tar -xzf results/native-mi250-20261112/evidence-final.tar.gz \
  -C results/native-mi250-20261112/collected
```

`operators/package_native.py` builds all 24 current operator definitions,
reconstructs the combined packages, and audits them. It refuses an
existing `packages/mi250-native/` destination. Use a separate checkout when
reconstructing the committed delivery. The earlier queue packages and their
original three FP64 implementations remain reproducible with archived sources.
