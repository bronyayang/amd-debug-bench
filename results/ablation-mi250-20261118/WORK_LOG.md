# November 18: unified WaveFix evaluation

User requested more model comparisons, input-information ablations, and patch
analysis. Work lives in `/home/shijyang/amd-kernel-debug-bench/ablation`; new
records live here and in `runs/ablation-mi250-20261118`.

- Read saved MI250 access notes; queried cached hosts directly without
  Conductor discovery. c20-23 and c10-08 have resident training processes;
  c19-48 has active captioning jobs. Those workloads were left untouched.
- c11-23 reported eight idle devices with ~13 MB resident VRAM per device, no
  KFD process entries, and the exact pinned benchmark image. Select devices
  0–3; HIP capacity and backend header checks precede evaluation.
- Refreshed Gateway catalog: 90 entries. Saved only deployment identifiers,
  provider/capability labels, and context/output limits in the public catalog.
  Three neutral API preflights succeeded (not benchmark repairs).
- New namespace combines the frozen 72-task and nine-task registries. Original
  code, task packages, validation evidence, and experiments remain unchanged.
- New comparison: three deployments × 81 tasks × four conditions = 972
  episodes. See `../../ablation/PLAN.md`. No scored model calls yet at this
  implementation checkpoint.
- All 90 local tests pass, including package equality against published
  `57ea11c`, 81-task coverage, no-report isolation, hidden-feedback boundary,
  self-review regression retention, and feedback recovery/early stopping.

Numerical results and launch status will be recorded separately. A configured
matrix is not evidence that its episodes have completed.

## GPU preflight and launch

- Initial source staging omitted the unchanged research catalog imported by
  `queue_cases.py`. No model episodes had started. Archived the failed setup
  under `setup-a1/` and the unused manifest in
  `runs/ablation-mi250-20261118-setup-a1`. Added the dependency to the hashed
  source set, restaged, and froze the experiment again at source commit
  `d92dd034434409033c1914cf8c96e05f1ec6ba9d`.
- The pinned Torch/HIP versions and all 384 headers match. Four selected
  gfx90a devices each had 68,509,761,536 bytes free by the HIP query.
- Fourteen full-input GPU preflight submissions passed their expected outcomes:
  healthy/faulty pairs for amd001, amd049, amd055, amd065, ch001, ch004, ch007.
  All healthy inputs pass; faulty pass/fail patterns match frozen definitions.
  This covers 162 configurations × three repetitions = 486 invocations.
- All 94 local tests pass. Freeze and reporting/supervision code pushed at
  `50d88ab`. Scored model calls start only after preflight and freeze.
- The detached local supervisor is launched by `python3 -m ablation.monitor`.
  `launch.json` records its PID and timestamp; `supervisor.json` records current
  state. `evaluation/README.md` and `evaluation/metrics.json` update roughly
  once per minute. `runs/ablation-mi250-20261118/console.log` is the live log.
  API credentials remain local; the GPU container has no network access.
- Completion triggers GPU evidence collection, per-condition episode archives,
  final reporting, and removal of this experiment's container. Infrastructure
  failure stops new scheduling and preserves the container and responses for
  explicit recovery. It does not retry an already completed failed repair.

## Qwen transport recovery

Eight ch001 episodes completed for Sonnet and GPT-oss-20B. All four Sonnet
policies pass; GPT-oss-20B passes only feedback (compiler-error recovery), with
two numerical failures and one compilation failure in the other policies.
These are one-task observations, not full-benchmark accuracy estimates.

Qwen completed its neutral nonstreaming preflight, but long repair requests
repeatedly timed out without a saved model response. A neutral streaming
preflight passed. At 18:59 UTC all six active episode workers were waiting on
Qwen API requests; no Qwen repair had been scored. The original driver was
explicitly stopped for a recorded transport amendment. Prior completed scores
and responses are preserved. Pending journals become `interrupted_unknown`
with original bytes archived and unknown billing retained. See the plan's
transport amendment and `runs/ablation-mi250-20261118/recoveries/qwen-streaming-r1`.

The recovery changes Qwen to streaming delivery and grants up to three
transport attempts per pending request. It keeps the request content, token
cap, model defaults, model-proposal budget, selection rule, and GPU scoring
unchanged. Sixteen targeted ablation/recovery/report tests pass, including
saved-response reuse, preserving completed failures, and retaining unknown
calls. No new test data or model-selected patch is introduced by recovery.

The streaming recovery subsequently returned completed Qwen repair responses.
Its first three scored one-proposal episodes reached the 16,384-token cap with
empty final content and `finish_reason=length`. They are retained as no valid
submission under the configured budget, with no GPU numerical behavior claimed.
The response format adapter and numerical checker are unchanged. Other models
continued advancing to ch002. Run progress remains separate from the planned
972-episode total.

Additional read-only analysis covers all 513 historical final sources. In the
nine-task pipeline experiment, 19 of 46 passing MFMA-bearing submissions remove
MFMA source markers; seven of 23 passing ds_bpermute-bearing submissions remove
that operation. These are repeated submission counts and source-level flags,
not independent bug counts or measured speed regressions. See
`historical-patch-analysis/` and `ANALYSIS.md`.
