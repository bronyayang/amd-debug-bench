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

## November 19 progress check

- Confirmed the sweep stopped at 129/972 on November 18, 21:19 UTC after
  three incomplete Qwen streams exhausted the transport retry allowance.
  The local driver/supervisor were absent and the GPU container had only
  `sleep`; this was not an actively progressing experiment.
- Regenerated reporting and audited all 129 completed episodes, 223 proposals,
  and 4,428 GPU invocations. All provenance, score, and feedback-boundary checks
  pass. There are 68 numerical passes. Ten task IDs have all 12 settings;
  use their matched table rather than uneven partial-model denominators.
- Counted 77/85 completed Qwen proposals with empty final text at the 16,384
  output-token cap. Forty of its 43 episodes end without a valid submission.
  Recorded these separately from the unscored transport failure.
- Compared all 129 archived result files with the corresponding live run
  records, byte-for-byte. Preserved the earlier 18-episode snapshot and wrote
  `checkpoint-20261119.json` and `STATUS-20261119.md` for the new checkpoint.
- At 19:11 UTC, removed only this experiment's verified-idle container on
  c11-23 so the user's other queued work could acquire the node. Persistent
  workspace and local/GPU evidence archives remain intact. See
  `resource-release-20261119.json`. No model calls, GPU evaluations, prompt
  changes, result resampling, or new experiment launch occurred in this check.
- Recovery needs an available evaluator and a recorded transport policy;
  rerunning the existing recovery command alone will not reset the exhausted
  retry budget. Model-specific transport failures should not halt other models.

## November 19: authorized continuation

- Added `ablation/resume.py` with independent model queues, two workers per
  model, bounded journal-preserving transport retries, and a model-specific
  pause after three consecutive transport-failed episodes. The original
  scored sources and manifest remain unchanged. The recovery ledger is
  prepared only after replacement GPU validation and hashes every existing
  episode artifact plus the new operational sources.
- Twenty-six targeted tests pass, including preserving empty completed
  responses, not resetting retries on restart, retaining failed outcomes,
  isolating model outages, and stopping on GPU/integrity errors. All three
  Gateway deployments passed neutral connectivity checks with unchanged
  inference settings; these are not scored repairs.
- Selected c11-08 devices 0–3 from cached access notes after direct occupancy
  checks. Exported the exact pinned image from c20-23 using the previously
  verified 70-layer base/delta procedure. The three additional layers total
  1,158,923,055 bytes; the archive is 1,160,468,480 bytes with SHA256
  `720e88c7e378c39f44409c77b5529e3fc65b34afb739375c75c9ce617cf729c5`.
  All 73 destination image layers match. The exporter removed only its own
  redundant full archive after verifying the delta. Unrelated images/jobs
  were not changed.
- A transient SSH connection failure interrupted source verification after
  image installation. The replacement now reuses an authenticated connection.
  All 468 staged source hashes and 384 backend-header hashes pass; the same
  Torch/HIP versions and four gfx90a devices are confirmed. Healthy/faulty
  GPU preflight and actual resume status are recorded separately below.
- Added derived-report categories for empty length-limited responses,
  invalid submissions, and the initial failure type of recoveries. At the
  preserved 129-episode checkpoint, the six recoveries comprise two empty
  initial responses, two other invalid submissions, one compilation failure,
  and one numerical failure. The latter fixes the contiguous normalized
  output stride on GPT-oss-20B/ch008. No score changed.

### Replacement validated and sweep resumed

All 14 healthy/faulty GPU preflight submissions match their expected outcomes:
162 configurations, three repetitions each, 486 invocations. The new evaluator
also reports the same four public device identities as the frozen run.
`evaluator-r2/` records the image, source checks, environment, GPU checks,
container ID, and actual commands.

Recovery preparation preserved and hashed 1,798 existing episode artifacts,
including all 129 completed results. The extended audit passed, including both
transport-recovery preservation checks. At **November 19, 19:35 UTC / 11:35
PST**, detached supervisor PID 13522 started driver 13539. Direct process
inspection confirmed both live; the new progress record listed six active
episodes, two per model, with no infrastructure errors or paused model.
These PIDs and counts are observations, not substitutes for subsequent live
checks. `launch-r2.json`, `supervisor.json`, and the run's `progress.json`
provide current launch/progress evidence. New completed results are reported
separately from the 129 preserved outcomes.

At 19:37 UTC the resumed sweep reached **140/972**, with **11 new completed
episodes, ten passing**. No infrastructure errors or model pauses were recorded.
The first post-resume audit covered 137 completed episodes and passed all
checks; three more completed while the checkpoint was assembled. The eleven
new episode folders are preserved in `recovery-r2-first-results.tar.gz`, with
their result hashes and the audit coverage recorded in
`recovery-r2-first-results.json`. This snapshot does not imply completion of
the full matrix. The detached supervisor continues updating local reports.

## November 20: stopped at 511 episodes; checkpoint audited

- Direct process and host checks confirm the supervisor/driver are absent.
  The c11-08 evaluator container is exited (255), not removed, and is not
  marked OOM-killed. `/dev/kfd` and `/sys/module/amdgpu` are absent. Host
  boot and container-exit times are consistent with a restart on November 19
  around 23:05 UTC; the underlying cause and missing driver are unverified.
  This is not the scheduled 36-hour evaluator sleep expiry.
- The last completed result is timestamped November 19, 21:09:04 UTC. The
  supervisor stops November 20 at 20:48:18 UTC after active requests drain.
  Saved GPT `amd001` GPU transport errors explicitly say the evaluator
  container is not running. Qwen has two additional exhausted streaming
  requests on `amd053`. All unfinished episodes remain unscored.
- Regenerated the report and audited all 511 episodes, 814 proposals,
  865 associated API records, and 18,291 GPU test invocations. All scored
  input, feedback-boundary, score, and recovery-preservation checks pass.
  There are 415 passes and 461 unfinished episodes. No new API or GPU call
  was made during this status check.
- Sonnet finished all 324 episodes with 323 passes. Its sole final failure
  is `amd041 / one_response`; recorded the DPP source difference and the
  five failed configurations without claiming an unverified compiler cause.
  GPT's same 33 operator/pipeline tasks score 17/33, 22/33, 23/33, and 26/33
  across no-report, report, self-review, and feedback. Thirteen task IDs are
  fully matched across every model and condition.
- Qwen has 96/104 completed proposals with empty length-limited final text;
  51/54 completed episodes end without a valid submission. Preserve this
  distinction from both executed numerical failures and unscored API errors.
- Compared every archived result to the corresponding local result file:
  128 no-report, 128 report, 127 self-review, and 128 feedback, all identical.
  Saved `archive-verification-20261120.json`, `checkpoint-20261120.json`,
  `evaluator-status-20261120.json`, and `STATUS-20261120.md`. Earlier snapshots
  and ledgers remain intact. No recovery, driver change, prompt change, or
  resampling was performed; continuation needs a working, validated evaluator.

## November 23: status rechecked; no new completed episodes

- Direct SSH check at 23:24 UTC (15:24 PST) confirms c11-08 still lacks
  `/dev/kfd` and `/sys/module/amdgpu`; `rocm-smi` reports an uninitialized
  driver. The recorded evaluator container remains exited (255), with the
  same November 19 exit time. The shared experiment workspace is present.
- No local experiment supervisor or driver is running. Progress remains
  **511/972 completed, 415 passes, 461 unfinished**. No result has been
  completed since November 19 at 21:09:04 UTC; the supervisor's recorded stop
  time remains November 20 at 20:48:18 UTC.
- Verified the hashes of the November 20 checkpoint artifacts, four episode
  archives, and all 511 completed result files. They are unchanged, so the
  previous 511-episode audit remains applicable; no fresh GPU evaluation or
  repeat full artifact audit was needed.
- Saved `evaluator-status-20261123.json`. This check makes no model call,
  starts no GPU work, and does not restart the experiment. Continuation still
  requires restoring or replacing the evaluator and validating its environment.

## November 23: authorized replacement and continuation

- User explicitly asked to resume on other nodes. Direct checks of cached
  c11-23, c14-08, and c10-33 found idle GPUs; c11-23 already has the exact
  pinned image. Selected c11-23 devices 0–3. No Conductor rediscovery, driver
  reload, or changes to unrelated containers were needed.
- New container `wavefix-ablation-20261123-r3`, ID
  `77e5df0fbc2df91a68ace13c20fb009ae0419ac272df1b0af7bd04a36c076957`.
  Same isolated network, 48 GiB memory, 16 CPU limit and shared workspace.
  Container lifetime is bounded to seven days; the supervisor releases it
  after the driver drains. No Gateway credentials are copied to the container.
- Verified 73 image layers, 468 staged source hashes, 384 backend headers,
  matching Torch/HIP versions and four gfx90a public device identities.
  All 14 healthy/faulty checks have expected outcomes: 162 configurations,
  three repeats each, 486 GPU invocations. See `evaluator-r3/`.
- Added a separate R3 recovery adapter; both previous adapters remain frozen.
  It archives the four replaceable canonical GPU transport errors and appends
  new numbered transport attempts. All completed outcomes and saved responses
  are reused. A bounded three-attempt API transport allowance is recorded once
  for unfinished requests; restarting does not reset it. Scored model settings,
  prompts, tests, and repair budgets are unchanged.
- All 38 targeted tests passed, including response replay, retry bounds,
  independent queues, preservation of failed outcomes and transport evidence,
  refusal to silently resolve inflight calls, and existing report/client tests.
  Actual launch and first resumed outcomes are recorded below when observed.

R3 preparation preserved **7,212 immutable episode artifacts**, archived four
canonical GPU transport-error reports, and passed the extended audit on all
511 completed episodes. Both unfinished Gateway deployments responded to
neutral connectivity prompts. The recovery ledger and archived prior-error
bytes are published in `recovery-r3.json` and `recovery-r3-evidence.tar.gz`.

At **November 23, 16:20 PST / November 24, 00:20 UTC**, detached supervisor
PID **37045** started driver **37062**. Direct process inspection confirmed
both live. Initial R3 progress lists four active episodes, two each for GPT
and Qwen, with no infrastructure errors or paused model. Sonnet's completed
324 episodes are reused. `launch-r3.json` records the launch; subsequent
progress and first outcomes are separate observations below.

At 16:21:48 PST, the first R3 snapshot contains **three new completed episodes,
all passing**, taking the total to **514/972**. These are GPT `amd001` in
one-response, self-review, and no-report conditions. The first two reuse
responses blocked by the old evaluator; the no-report response is newly
generated. All **514 episodes, 819 proposals, and 18,399 GPU invocations**
pass the extended audit, including preservation of both prior recoveries and
R3's archived transport errors. The three completed folders are preserved in
`recovery-r3-first-results.tar.gz`; hashes and audit coverage are in the
matching JSON. Later progress remains live and is not part of that fixed
snapshot. No errors or model pauses were recorded at this checkpoint.

## November 26: both Sonnet and GPT complete; Qwen continues

- Checkpoint reaches **735/972 episodes, 593 passes**. All 324 Sonnet episodes
  and 324 GPT episodes are complete. Qwen has 87 completed episodes and all
  237 remaining cells. Full matched GPT counts are 59/81 without a report,
  65/81 with the report, 66/81 with self-review, and 74/81 with feedback.
- Artifact audit passes for all 735 episodes, 1,178 proposals, 1,238 associated
  API records, and 25,212 GPU invocations, including all recovery-preservation
  checks. Archived the completed folders and verified all 735 result bytes.
  The dated checkpoint preserves hashes and complete-model comparisons.
- Direct process inspection confirms supervisor 37045 and driver 37062 alive.
  The c11-23 evaluator is running and healthy, with only its idle sleep process
  at inspection. Qwen API requests are the current bottleneck. One feedback
  episode on amd062 exhausts transport retries and remains unscored; the queue
  continues. No model pause or GPU transport error appears at the checkpoint.
- Corrected an initial calendar-age interpretation of a 66-hour request wait.
  The two requests finish as API errors after 420.348 and 364.712 monotonic
  seconds; process elapsed time is about 3.4 hours. Calendar timestamps and
  measured elapsed time disagree. `request-timing-check-20261126.json` retains
  the evidence; no restart or interrupted-call reclassification was performed.
- Qwen has 156/169 empty length-limited completed proposals; 80/87 completed
  episodes lack a final code submission. Six pass and one fails compilation.
  This distinction remains separate from the unfinished transport-failed cells.
- `STATUS-20261126.md` records the full comparison, scope breakdown, and
  interpretation. The status check leaves the experiment running with its
  existing prompts, budgets, and retry allowances, and launches no new scored
  calls independently of the already active driver.

## November 27: Qwen-only continuation after connection recovery

R3 stopped at 744/972 episodes on November 26 at 23:02 UTC. The existing
c11-23 container remained running after collection/cleanup SSH failures.
A new 744-episode audit passed, and renewed validation matched all image,
staged-source, header, runtime, and device identities. Six healthy/faulty
submissions passed their expected outcomes across 198 GPU invocations.
A separate Qwen connectivity call returned OK in 1.23 seconds.

The user requested continuation. R4 preserves all 10,398 episode artifacts
and prior ledgers, grants at most three new transport attempts per pending
Qwen request, and retains two workers and the existing pause rule. Completed
failures and empty responses are preserved. The prompts, token limits,
proposal policies, numerical tests, and scoring remain fixed. All 28 targeted
recovery/client tests passed. Prior supervisor status is separately archived.

At 22:09 PST, supervisor 65969 and driver 65970 resumed on the same container;
two Qwen requests became active with no new errors. Operational processes
must be inspected outside the restricted sandbox, whose process namespace
cannot see them. See STATUS-20261127.md and launch-r4.json. A live gateway
refresh found 75 text-generation models; extension candidates are documented
separately, and no new model was added to the frozen experiment.
