# AMD kernel debugging benchmark

Workspace: `/home/shijyang/amd-kernel-debug-bench`.
This project is separate from the Overleaf proposal and the generic Triton pilot
in `/home/shijyang/gpu-fault-bench-pilot`.

The first objective is to validate a small corpus of AMD-specific injected faults
before implementing a scored LLM experiment. See `FINDINGS.md` and `EXPERIMENTS.md`
for current status. Candidate kernels are small HIP programs using wave64
collectives, AMD lane intrinsics, and raw buffer descriptors on gfx950.

## Layout

- `cases.py`: private sources, mutations, test configurations, and ground truth.
- `bridge.hip.cpp`: fixed launch bridge, compiled with each candidate.
- `bench.py`: corpus generation, HIP compilation, process-isolated execution,
  independent CPU references, guards, immutable-input checks, and evidence export.
- `corpus/private/`: generated original/faulty/restored sources and private tests.
- `corpus/validation/<run>/`: environment, per-variant reports, compiler/worker logs,
  and admission summary. `corpus/cache/` holds compiled binaries and build logs.
- `packages/`: exported agent-facing cases, created after GPU validation.
- `results/<run>/`: container digest, source hashes, and scheduler logs.
- `provenance/`: source audit records that motivate the synthetic cases.

## Commands

```bash
python3 bench.py build --root corpus
python3 bench.py validate --root corpus --run first-validation --repeats 3
python3 bench.py pack --root corpus --run first-validation --destination packages/baseline
python3 bench.py evaluate --root corpus --case amd002 \
  --candidate /path/to/kernel.hip --split heldout --output candidate-result.json
```

Build and pack use standard Python. GPU commands require ROCm PyTorch and hipcc.
The initial cohort explicitly requires gfx950 and verifies a 64-lane wave.
The worker script uses an immutable, previously tested ROCm/Miles image and one
scheduler-assigned GPU. Python references compute exact integer results on CPU.

Admission requires every original and restored configuration to pass, each
mutation to match its declared triggering and dormant behavior, and outcomes
to remain stable over three launches per configuration. Four visible and five
withheld configurations per case give 27 launches per variant, 81 per mutation.
The restored source reverses the known mutation; it is an oracle control and
must never be described as a model-generated repair.

Only exported task packages belong in an agent workspace. Private evaluator code,
source controls, hidden configurations, and validation reports contain answers.
Process isolation and timeouts support these trusted experiments; this is not a
security sandbox for hostile code. Restricting edits to GPU code and excluding
host computation remains a review criterion. Guard regions detect the selected
writes, not all invalid reads or arbitrary memory corruption. A process failure
is recorded separately from an expected numerical defect.

`amd_reference.md` is a draft shared reference note for the proposed second
condition; it is not frozen for a scored experiment. The API-backed agent loop
is not implemented yet. No LLM success rate or documentation benefit has been
measured. Export refuses cases without a successful GPU admission record.

## Current execution status

Local Python/shell checks and mutation/control audits pass. GPU validation is
pending: on 2026-10-07 the SPUR gateway authenticated but timed out before a usable
shell, and the configured MI300 fallback timed out during SSH banner exchange.
No native-case GPU job has been submitted. Remote transfer completion could not
be confirmed. `submit_spur.sh` is ready to run on the SPUR login host after the
project files have been transferred and their hashes verified.
