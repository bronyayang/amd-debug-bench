# Operator challenge

Nine MI250-validated tasks extend the completed 72-task benchmark. They use three
complete pipelines and ask the model to locate and repair faults from the full
source and integration-test failures. They share those pipelines; they are not
nine independent production bugs. Their empirical difficulty has not yet been
measured. Validation retained 1,134 invocations for the final nine definitions,
plus 126 invocations from the initial version of the corrected attention task.

| IDs | Complete operation | Main implementation features |
|---|---|---|
| ch001–ch003 | Strided masked attention and log-sum-exp | FP16 MFMA, LDS swizzles, padded intermediates, two-wave softmax, empty rows |
| ch004–ch006 | Grouped GEMM with split-K and residual | BF16 MFMA, variable group sizes, transposed/padded storage, partial K tiles, merge |
| ch007–ch009 | Residual layer normalization and quantization | FP16/BF16 vector loads, block reductions, LDS lane permutation, INT8/FP16/FP32 outputs |

Each task has four visible and ten hidden configurations. The hidden set includes
different shapes, layouts and values. GPU validation checks healthy, faulty and
restored variants against an independent scalar CPU reference, with three trials
per configuration. Input/output/workspace guards and output poisoning are used.
These checks do not prove race freedom or correctness on every possible input.
Alternative correct GPU implementations are allowed; there is no speed threshold.

The proposed repair scope is six L3 and three L2 tasks. These labels describe
local versus coordinated changes, not a measured model success rate. The
[comparison protocol](PLAN.md) defines one response, three self-review responses,
and up to three responses with execution feedback. All conditions use the same
initial task information. No model gets browsing or hidden-test feedback.

The implementations extend the repository's native attention, grouped GEMM and
quantization work. Source connections below are mechanism or implementation
lineage; the injected edits are authored for this extension and are not claimed
to reproduce the linked upstream changes exactly.

| Task | Source connection |
|---|---|
| ch001 | rocWMMA [#501](https://github.com/ROCm/rocWMMA/pull/501) motivates distributed fragment/layout consistency; native attention derives from the earlier CK [#3564](https://github.com/ROCm/composable_kernel/pull/3564) adaptation. The LDS-swizzle injection is new. |
| ch002 | AITER [#1631](https://github.com/ROCm/aiter/pull/1631) motivates explicit physical strides. This task injects an intermediate probability-pitch disagreement. |
| ch003 | The repository's [AMD source audit](../provenance/source_audit.json) documents wave/subgroup semantics. This is a new wave-width injection in a two-wave softmax. |
| ch004 | The native grouped GEMM extends the earlier CK [#3466](https://github.com/ROCm/composable_kernel/pull/3466) adaptation. The group-prefix offset injection is new. |
| ch005 | AITER [#7637](https://github.com/ROCm/aiter/pull/7637) motivates tile-aligned split-K partitioning; this task exercises it in a strided BF16 MFMA pipeline. |
| ch006 | rocWMMA [#501](https://github.com/ROCm/rocWMMA/pull/501) motivates fragment ownership consistency. This task injects a distinct MFMA accumulator-output interpretation error. |
| ch007 | The source audit documents wave64 reductions; AITER [#6677](https://github.com/ROCm/aiter/pull/6677) informs the vectorized quantization context. The statistics reduction injection is new. |
| ch008 | AITER [#6598](https://github.com/ROCm/aiter/pull/6598) motivates producer/consumer padding consistency. This task uses a different normalization-to-quantization intermediate. |
| ch009 | The source audit records CK lane-permutation byte-address semantics. This injects that unit error into the quantization maximum reduction. |

Run from the repository root:

```bash
python3 -m challenge.runner build --root corpus-challenge
python3 -m challenge.runner validate --root corpus-challenge --run local --repeats 3
```

`challenge.runner` installs its task registry only in its own process. Ordinary
`bench.py` commands and all historical packages retain the original 72 tasks.
Construction records are in `results/challenge-mi250-20261113/WORK_LOG.md`.
