# First operator task cohort

This guide records the original six-task delivery. The current operator set has
24 tasks, including [18 queue implementations](QUEUE.md). Use
`packages/mi250-native/` for the current evaluator; the original packages and
evidence below remain reproducible with their archived source snapshots.

Six source-grounded tasks extend the original 48 compact kernels. Each task
contains an editable HIP file with the operator's host invocation and device
kernels, an operation contract, visible failures, and device metadata. The
existing model repair loop and remote worker support these tasks.

| Task | Operation | Source mechanism | Repair scope |
|---|---|---|---|
| amd049 | Split-K GEMM with alpha/beta | Partition planning disagrees with whole-tile reads | L3 |
| amd050 | FP64 GEMM with packed output | Epilogue scales only one member of a packed pair | L2 |
| amd051 | Routed expert projections | XCD-style scheduling drops/duplicates occupied tiles | L3 |
| amd052 | Two-stage gated projection | Producer launch mixes weight rows and intermediate columns | L3 |
| amd053 | BF16 weighted reduction | Zeroing and cast decisions disagree with the selected output type | L2 |
| amd054 | Scan plus base offsets | hipCUB/rocPRIM receives misaligned caller-owned scratch | L3 |

These levels classify repair scope. GPU validation establishes the injected failure and
known repair; model performance is measured separately. No new model success rate is
reported for this cohort. The packed-output task is deliberately a bounded L2
candidate; the cohort is not six equally difficult problems.

## What was preserved and adapted

[Provenance](provenance.json) links each task to its archived upstream source.
Five tasks are new HIP adaptations of specific mechanisms, not builds of the
complete faulty upstream libraries. The scan task actually invokes the installed
hipCUB/rocPRIM scan and reproduces its reported address-dependent corruption.

- amd049 retains separate split planning, whole K-tile reads, output
  initialization and atomic accumulation. The upstream BF16/Triton path is
  represented by exactly comparable FP64 arithmetic on smaller matrices.
- amd050 retains two FP64 outputs per packed epilogue and a scalar dispatch
  path, plus alpha/beta and storage transposes. It does not reproduce Tensile's
  Python register generator or its exact emitted assembly.
- amd051 retains occupied routing tiles, a temporary projection, and atomic
  combination. The scheduling permutation comes from XCD tuning; MI250 is not
  claimed to have the original eight-XCD topology.
- amd052 retains gate/up layouts, padded intermediates, launch units, scratch
  contents and a second-stage consumer. It uses FP64 and ReLU, without native
  gfx950 FP8/E8M0 formats, quantization scales, or the full MoE dispatch stack.
- amd053 retains the direct BF16 and accumulated FP32 paths and their invoker
  decisions. A weighted reduction replaces convolution; direction/dilation
  select representative paths. BF16 rounding and storage are implemented in
  this file, without a MIOpen dependency.
- amd054 retains the size-query/execution API, arbitrary scratch suballocation,
  the actual parallel scan, and varying tile-boundary errors. Backend header
  hashes and the image ID are essential reproduction metadata. A newer fixed
  backend may make the faulty wrapper pass; revalidate on another environment.

The independent Python references compute the mathematical operations without
following the GPU partition, tile-scheduling or workspace logic. Dyadic inputs
make the numerical comparisons exact, including atomic sums. This does not
evaluate general floating-point error or tolerance selection.

## Use the delivered tasks

The six task packages are in `packages/mi250-operators/`. Give a repair model
only one package's five files. `healthy/`, `corpus-operators/private/`, the
research archive, this author guide, and the source evidence contain answers.

On the recorded MI250 environment, evaluate a returned file with:

```bash
python3 bench.py evaluate --root corpus-operators --case amd049 \
  --candidate /path/to/kernel.hip --split visible --repeats 5 \
  --output candidate-visible.json
```

For final scoring use `--split all`. Keep that result out of further model
feedback. The existing `harness.py` and `gateway_sweep.py` accept these case IDs
with `--root corpus-operators --packages packages/mi250-operators`.
For the nondeterministic scan task, use repeated final checks; a single pass is
weak evidence. The automatic local and remote repair evaluators use five
repeats per scan test and one per test for the other tasks.

The compiler and each submitted process have time limits (90 and 150 seconds).
The evaluator caps requested workspace at 64 MiB per invocation. There is no
performance threshold relative to the reference implementation. Alternative
correct GPU algorithms and scratch clearing are allowed. Guards detect writes
outside the allocated views; they are not a complete memory-safety detector.

## Reproduce construction and validation

```bash
python3 bench.py build --root my-operators \
  --cases amd049,amd050,amd051,amd052,amd053,amd054
python3 bench.py validate --root my-operators --run my-mi250-run \
  --cases amd049,amd050,amd051,amd052,amd053,amd054 --repeats 5
python3 bench.py pack --root my-operators --run my-mi250-run \
  --destination packages/my-operators
```

Each task has four visible and six held-out configurations. Five repeats of
healthy/faulty/restored versions give 150 operator invocations per task. One
operator invocation may enqueue multiple kernels; invocation counts are kept
separate from the original benchmark's kernel-launch counts.

For the delivered cohort, `mi250-operators-a1` supplies amd049/050/053,
`mi250-operators-a2` supplies amd052, and `mi250-operators-a3` supplies
amd051/054. Original failed or superseded checks are preserved. After restoring
the evidence archive, the packages can be regenerated with:

```bash
python3 operators/package.py --root corpus-operators \
  --runs mi250-operators-a1 mi250-operators-a2 mi250-operators-a3 \
  --destination packages/recreated-operators --output recreated-cohort.json
```

The packager checks each source/contract/definition against its specific passing
run. It does not promote a rejected case or combine a changed source with old
evidence. See [the validation report](../results/operators-mi250-20261112/README.md)
for measurements and construction corrections.
