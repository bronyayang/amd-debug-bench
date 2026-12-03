# WaveFix: AMD GPU kernel debugging benchmark

The project builds an AMD-semantics fault-injection benchmark, a debugging
harness, and an empirical analysis of model repairs. This repository contains
81 GPU-validated tasks: 48 compact kernels, 24 operator tasks, and nine tasks
using complete GPU pipelines. It also includes
the GPU evaluator, LLM repair loop, and Gateway model screening.
The Overleaf proposal is maintained separately.

**Repair-scope breakdown: 48 L1, 15 L2, 18 L3.** All 81 are validated on MI250.
The historical 72-task and nine-task experiment records remain available.

**Completed course evaluation (November 28):** seven deployments, 81 tasks,
and four conditions completed all **2,268 episodes**. Qwen is withdrawn.
See the [correctness and model-usage analysis](results/course-mi250-20261127/analysis/README.md).
The completed [MI250 latency experiment](results/performance-mi250-20261129/analysis/README.md)
measures all **1,891 successful episodes** (1,690 distinct sources) against
their working implementations. All 16,373 configuration comparisons pass the
timing checks. Ninety repairs are over 10% slower and nine exceed 2× latency;
the original inputs and functional scores are unchanged.
The [absolute latency summaries](results/performance-mi250-20261129/analysis/absolute/README.md)
also give working and repaired GPU operation times in milliseconds, using
the same task and configuration weighting as the ratios.

**Completed lenient-extraction rescore (November 30):** rescoring saved responses
on MI250 recovered passing kernels from 89 of 131 multiple-block submissions
and none of 36 submissions without a complete recognized block. Counterfactual
one-response and self-review success rises to **482/567 (85.0%)** and
**505/567 (89.1%)**, respectively; feedback retains its original score because
changing extraction could change its later proposals. See the
[report and evidence](results/lenient-rescore-20261130/README.md).

**Original unified experiment (November 18):** the [frozen protocol](ablation/PLAN.md)
compares Claude-Sonnet-5-5, GPT-oss-20B, and Qwen3.8-Flash-Next on all 81 tasks
under four conditions: no initial failure report, report plus one response,
three self-review proposals, and up to three proposals with execution feedback.
The matrix contains **972 episodes** and uses three executions per test on MI250.
See [current numerical results](results/ablation-mi250-20261118/evaluation/README.md)
and the [work log](results/ablation-mi250-20261118/WORK_LOG.md) for actual
completion status; scheduled episodes are not completed results.
The [current 24 operator packages](packages/mi250-native) include **18
implemented tasks from the preserved candidate queue**, covering attention,
quantization, grouped GEMM, DPP reductions, real buffer loads above 2 GiB, routing,
top-k and attention gradients. **Three existing tasks now use native FP16/BF16,
MFMA matrix instructions, vector memory accesses, and mixed output storage.**
See the [native implementation guide](operators/NATIVE.md) and
[current validation evidence](results/native-mi250-20261112/README.md).
Levels describe repair scope. Model performance on all 72 tasks is now measured
in the [frozen MI250 evaluation](results/evaluation-mi250-20261112/ANALYSIS.md).

The earlier [24-task queue delivery](results/queue-mi250-20261112/README.md)
preserves the previous FP64 versions. These revisions replace the same three
task IDs; they do not increase the benchmark count.

The [first six-task delivery](results/operators-mi250-20261112/README.md) and
its original packages remain as historical artifacts. Reproduce those with
their pinned source snapshots; the shared evaluator has since changed.

**MI250 and MI355X validation: 48/48 tasks on each GPU, 3,888 executions per
platform.** See [running instructions](docs/RUNNING.md) for the model harness and
[validation results](results/VALIDATION.md) for the measured GPU checks.

**Gateway pilot:** all 67 text-generation entries were tried on three tasks.
60 models completed all three tasks; 57 repaired all three. Seven models had
incomplete runs because of API failures. See the [results and analysis](results/model-screen-20261110/README.md).

**Full evaluation:** three Gateway deployments completed all 72 tasks once
without and once with the existing AMD reference note: **432/432 final numerical
passes and 393 first-response passes**. The final score has a ceiling under three
attempts. One passing patch has concurrent duplicate output writes, recorded as
a separate static-review concern. See the [analysis and evidence](results/evaluation-mi250-20261112/ANALYSIS.md)
for per-model/level results, reference comparison, token usage and retained outage
history. Numerical success does not establish race freedom or performance.

**Earlier pipeline experiment:** [nine MI250-validated tasks](challenge/README.md) use complete attention, grouped GEMM, and normalization/quantization pipelines. Their [frozen comparison design](challenge/PLAN.md) separates one response, self-review, and execution feedback. These tasks are included in the unified 81-task experiment above. The earlier comparison completed all **81 episodes**: one response **24/27**, self-review **22/27**, and execution feedback **23/27**. It exposes numerical failures and a self-review regression, while the strongest deployment still passes all nine tasks in every condition. See the [complete results and analysis](results/challenge-mi250-20261113/ANALYSIS.md).

**Operator extension:** the [three-tier extension design](docs/DIFFICULTY_TIERS.md)
uses real AMD bug-fix PRs to move from local repairs to complete operators and
interactions between layouts, addressing, and pipeline stages. The
[expanded PR investigation](research/amd-prs-expanded-20261111/README.md)
identifies **31 candidates: 13 for Level 2 and 18 for Level 3**, selected from
64 reviewed PR records. That shortlist is historical. **18 of those designs
are now implemented and validated; 13 remain pending** (3 L2 and 10 L3).
The first six operator tasks came from separate records in the broader research.

**Unpruned research:** the [broader source archive](research/amd-bugs-unpruned-20261111/README.md)
retains **14,856 PR/issue records from 11 repositories**, with complete captured
descriptions, issue comments and PR review summaries. The
[new technical notes](research/amd-bugs-unpruned-20261111/DEEP_REVIEW.md)
document **50 scoped source assessments**, 44 beyond the earlier 64-record review,
and connect failures to triggering inputs, hardware requirements and evaluation
pitfalls. Patch and inline-review downloads remain incomplete after GitHub's
REST quota was exhausted. These are research records, not additional tasks.

## Corpus

The expanded cohort has **48 GPU-validated synthetic HIP tasks**, up from six.
It covers ballots, scans, shuffle widths, hardware lane counters, lane uniformity,
scalar/vector buffer operations, packed integer arithmetic, byte permutations,
DPP controls, and multi-wave indexing. There are 12 named groups, 41 mutation
mechanism identifiers, and 39 kernel-context labels. Some labels share broader
semantics or mathematical operators; these numbers are not counts of independent
production bug families. Seeds and repeated launches are test conditions.

The kernels are compact and use exact int32 references. Buffer payload cases
also exercise representation conversions. Forty-six tasks use 64-thread rows;
two use 128-thread rows containing two full waves. The supported targets are
MI250/gfx90a and MI355X/gfx950; task packages retain the GPU they were validated on.

See `results/CATALOG.md` for the per-case mechanism/context inventory and admission
status, `FINDINGS.md` for debugging findings, and `EXPERIMENTS.md` for failed and
successful runs. GPU admission is separate from an LLM repair result: a restored
source simply reverses a recorded mutation and is a known-correct control.

## Layout

- `cases.py`, `expanded_cases.py`: private healthy source, one source mutation per
  task, contracts, test configurations, and mechanism/context labels.
- `operator_cases.py`, `operator_data.py`, `operator_runtime.py`, `operators/`:
  original operator definitions, scalar references, variable-shaped execution,
  source provenance, and delivery/audit tools.
- `queue_cases.py`, `queue_data.py`: 18 queue implementations and independent
  mathematical references. `native_cases.py`, `native_data.py`, and
  `native_runtime.py` upgrade three of these with native precision and mixed
  storage. `corpus-native/` contains all 24 current operators;
  `packages/mi250-native/` contains their agent-facing packages.
  Private directories and research/provenance files contain answers.
- `case_data.py`: independent scalar Python input generators and references for
  expanded cases. The original six use their existing Torch CPU references.
- `bridge.hip.cpp`: fixed HIP launch bridge supporting 64- and 128-thread rows.
- `bench.py`: build, compile, isolated GPU execution, admission, and task export.
- `harness.py`, `model_client.py`: bounded model repair loop, Chat Completions,
  streaming, Responses, and native Claude clients; final scoring and cost records.
- `gateway_sweep.py`: common task pilot across a saved Gateway model catalog.
- `report_pilot.py`: model results with explicit API retry history and preserved
  scores from tasks completed before an API interruption.
- `remote_evaluator.py`, `remote_worker.py`: run GPU tests remotely while API
  credentials and model conversations stay on the local machine.
- `audit.py`, `tests/test_evaluator.py`: source/test audits and evidence-integrity
  checks that run locally without a GPU.
- `corpus-expanded/`: generated sources, private ground truth, candidate task
  files, and manifest. Private files contain answers and are not agent inputs.
- `corpus-expanded/validation/<run>/`: full per-variant GPU reports, source copies,
  compiler/worker diagnostics, and an environment/admission summary.
- `packages/`: task packages exported only after GPU admission.
- `results/`: catalogs, compilation reports, run summaries, and evidence archives.
- `provenance/`: pinned CK/AITER source references and license notices. References
  establish implementation context; current referenced code is not claimed faulty.

## Build and inspect

```bash
python3 bench.py build --root corpus-expanded --refresh
python3 bench.py inventory
python3 audit.py --root corpus-expanded --output results/corpus-audit.json
python3 -m unittest discover -s tests -v
```

Use `build --refresh` after editing definitions. It regenerates sources and
manifests while preserving historical validation directories. Each GPU run saves
the exact source it executes. Changed source, contracts, tests, or reference code
invalidate prior export eligibility. Keep a source snapshot with each run.

## Compile and validate

Cross-compilation needs HIP but no GPU or PyTorch:

```bash
python3 bench.py compile --root corpus-expanded --arch gfx950 \
  --output results/compile-gfx950.json
```

GPU validation requires ROCm PyTorch, hipcc, and a gfx90a or gfx950 device:

```bash
python3 bench.py validate --root corpus-expanded --run validation-name --repeats 3
python3 audit.py --root corpus-expanded --output results/corpus-audit.json \
  --validation corpus-expanded/validation/validation-name/summary.json
```

All healthy and restored tests must pass. Every faulty test must match its
declared triggering or benign behavior. Outputs must be stable across three
launches, inputs unchanged, and output guards intact. A crash, compile error, or
untriggered mutation does not satisfy these numerical-fault admission criteria.
Four visible and five withheld configurations, three repeats, and three variants
give **81 executions per case**, or **3,888 for a fully executed 48-case cohort**.

`--cases amd001,amd002` selects a subset. The GPU wrapper uses one
scheduler-assigned device, a pinned image, per-process timeouts, and a bounded
container run. On SPUR, use `BENCH_DIR=/path/to/repo bash submit_spur.sh` after
transferring the source and building the corpus. `BENCH_CASES` can select a subset.

## Export or evaluate a patch

```bash
python3 bench.py pack --root corpus-expanded --run validation-name \
  --destination packages/amd-baseline
python3 bench.py evaluate --root corpus-expanded --case amd002 \
  --candidate /path/to/kernel.hip --split heldout --output candidate-result.json
```

Export refuses non-admitted or changed cases. It uses the visible evidence from
the selected validation run, not whichever run happened most recently. Each task
contains only faulty source, operation contract, visible evidence, task text, and
device metadata. Keep the evaluator, correct sources, mutation labels, and
withheld inputs outside the model inputs. The repair loop sends only the exported
task files and visible-test feedback to the model.

Process isolation and timeouts support trusted debugging experiments; they are
not a security sandbox for hostile programs. GPU-only edits and absence of
hard-coded answers remain patch-review criteria. Guard padding detects selected
invalid writes rather than all memory errors.

## Measured status

The final MI355X run **admitted all 48 cases across 3,888 kernel executions**.
Job 201806 completed successfully with exit status `0:0` in 4 minutes 38 seconds.
Every healthy/restored configuration passed; each fault matched its declared
triggering and benign behavior across three repeats. Inputs and output guards
remained intact. All 48 task packages are in `packages/amd-baseline/`.

The November 10 MI250 run also admitted all 48 cases across 3,888 executions,
using the same kernel sources and input definitions. Its packages are in
`packages/mi250/`, with full evidence in `results/mi250-20261110-evidence.tar.gz`.

The earlier 40-case MI355X run admitted 36 cases over 3,186 executions. Its four
rejected cases exposed construction errors, which are documented and corrected;
the evidence is preserved.

The local suite has 82 passing tests, including challenge reference, protocol,
and request-journal checks, with MI250 integration checks for the original
and native operator paths.
The Gateway pilot recorded 176 successful repairs across 185 completed model-task
runs, with API failures and unattempted tasks kept separate. Earlier API-format
failures and the corrected C++ fence-parser defect remain in the evidence.
The later 72-task, two-condition evaluation is complete and reports the
reference-note comparison separately from this pilot. Pilot findings and examples are in
[the analysis](results/model-screen-20261110/ANALYSIS.md).

The complete final run can be restored from the committed evidence archive:

```bash
tar -xzf results/gpu-201806-evidence.tar.gz
python3 audit.py --root corpus-expanded --output results/corpus-audit.json \
  --validation corpus-expanded/validation/gpu-201806/summary.json
```
