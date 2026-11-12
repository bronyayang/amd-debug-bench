# Native precision and execution structure

Work directory: `/home/shijyang/amd-kernel-debug-bench`.

The user requested more realistic kernels, including FP16, and authorized
implementation, MI250 validation, commit and push. This batch upgrades existing
amd055/057/059 under the same IDs. It does not increase the task count.

- Read saved MI250 access notes. c20-23 is reachable; direct preflight found
  no KFD processes and zero utilization. Existing unrelated containers remain.
- Reuse pinned image `sha256:c45bc3e84d4c3f6839fdf84a4f4a66958665ab4290c24a1cc3a8dd99375e6a2d`.
- Read archived CK #3564/#3466 and AITER #6677 patches and CK's native MFMA
  fragment layout definitions. New kernels remain authored adaptations.
- Implement a separately selected mixed-storage evaluator. Byte guards and
  representation hashes support FP16/BF16 and mixed output fields. Unchanged
  operator definitions retain the original runtime and hashes.
- amd055: FP16 inputs/probabilities/output, FP32 accumulation/softmax, two
  actual MFMA GEMMs, LDS tiles, and score/output descriptors.
- amd057: native FP16/BF16 storage, 16-byte vectors, four-wave max reduction,
  two-stage scale/quantization, actual INT8 output and separate FP32 scales.
- amd059: BF16 MFMA, FP32 residual/output, per-group K0/K1 descriptors,
  alternating LDS tile buffers and main-loop/tail execution.
- Construction validation is pending. No new GPU result is claimed yet.

L1/L2/L3 classify repair scope. Model success rates do not determine these labels.

## First MI250 attempt

- a1: amd055 and amd057 passed all construction checks, 300 operator invocations.
- amd059 failed compilation before any invocation: the authored `short4` alias
  collided with HIP's vector type of the same name. Rename to `short4v`; a2 will
  revalidate this exact corrected source. The failed compiler records are kept.

- a2: native BF16 GEMM passed all 150 invocations.
- Actual remote-worker checks passed, including an attention patch that passed
  visible shapes but failed hidden larger shapes, a correct alternative mask,
  discarded quantization tails, incorrect BF16 output rounding, and both old
  evaluator paths. No model API calls were made.
- All 216 additional healthy stress invocations passed. Embedded GPU ELF
  disassembly confirmed MFMA instructions and 16-byte global vector loads.
- Final definition review found an unused old scalar tolerance field inherited
  from the FP64 definitions of amd055/057. The native evaluator already used the
  correct per-output tolerances. Remove the stale field and revalidate those two
  exact definitions in a3; sources, inputs and scoring behavior are unchanged.

## Delivered cohort

- a3 passed all 300 invocations. Selected native evidence totals 450 invocations:
  300/300 healthy/restored pass, 90/150 faulty fail exactly as designated.
- Maximum healthy absolute errors on the selected configurations: attention
  3.0517578125e-5, quantized values/scales exactly equal to the reference, grouped
  GEMM 5.7220458984375e-6. These are observations under the declared tolerances.
- Packaged all 24 current operators in `packages/mi250-native/`. Exact evidence
  for 21 unchanged tasks is reused; the 48 original definitions still match.
  The combined audit passes: 120 package files, 3,600 selected operator
  invocations, 725 faulty failing invocations, all expected behavior satisfied.
- Current corpus: `corpus-native/`; complete native evidence:
  `results/native-mi250-20261112/`. The benchmark count remains 72.
- Corrected active documentation to define levels by repair scope, independent
  of model outcomes. The legacy `proposed_tier` JSON key is retained for schema
  compatibility; its values are not inferred from model repair experiments.
- Removed the completed benchmark container. Final direct node checks recorded
  no KFD processes and all GPUs at 0% use; unrelated containers remain. Remote
  source/evidence workspace is retained at
  `/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-native-20261112`.
