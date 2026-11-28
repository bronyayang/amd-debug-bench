# WaveFix catalog expansion — stopped

**Stopped at the user's scope correction on November 28, 07:26 UTC.** The stop
preserved 1,173 completed episodes and 41 interrupted API journals. The initial
stop receipt refers to retaining only the original three models; the user's
subsequent clarification selected a middle ground. The active
[eight-model course run](../course-mi250-20261127/README.md) continues five chosen
additions in a separate run, reusing 97 completed episodes and keeping all parent
artifacts unchanged. The other model queues remain stopped. The records below
describe historical checkpoints, not current running processes.

The expansion launched on November 27, 2026 at 22:36 PST (November 28,
06:36 UTC). It schedules **68 additional Gateway deployment IDs × 81 unchanged
tasks × four information policies = 22,032 episodes**. The original three-model
experiment is reused; its unfinished Qwen queue continues independently.

The [full model roster and progress snapshot](model-status-20261127.md) records
**1,091/22,032 new episodes completed and 48 active at 07:23 UTC**, alongside
755/972 completed in the original panel. Three endpoints are paused after
repeated API failures; other queues continue. Hardware is MI250 only.

**Audited recovery checkpoint: 06:56 UTC — 165 completed episodes and 48 active.**
The controller resumed after a truncated HTTP response exposed a missing
transport-error handler. The continuation preserves all 123 earlier completed
episodes and 1,797 artifacts, retains the same eight GPU workers, and adds no
transport attempts. Three incompatible requests were unscored; eight previously
exhausted requests remained exhausted. None stopped the other model queues.
The post-recovery audit verified 155 completed episodes and 6,534 GPU test
invocations. See the [recovery records](recovery-r1/README.md).

At the **06:39 UTC checkpoint**, all 68 models had received requests, **69
episodes were completed**, one request was rejected and left unscored, and **48
episodes were active**. No model was paused and no GPU infrastructure error had
stopped scheduling. API journals contain transient HTTP 426/504 errors; bounded
retries retain their history. These are progress counts, not a model ranking.

| Resource | Assigned evaluation GPUs | Container |
|---|---|---|
| MI250 c11-08 | 0–3 | `wavefix-scale-20261127-c11-08-g0` |
| MI250 c11-23 | 4–7 | `wavefix-scale-20261127-c11-23-g4` |
| Existing Qwen, c11-23 | 0–3 | `wavefix-ablation-20261123-r3` |

The new controller allows 48 concurrent episodes, at most two per model, with
eight GPU evaluators. Both new evaluators passed 396 combined validation
invocations using the original image, source and header hashes, and MI250 device
identity. Initial MI350 access checks failed. The user subsequently instructed
**not to use MI350 for this project**, so the evaluation stays on MI250 and the
earlier MI350 credential question is closed.

The first audit covers **57 completed episodes**, **85 proposals**, and **2,592
GPU test invocations**, including final reports from all eight evaluator slots.
It verifies frozen inputs, request histories, response provenance, token limits,
feedback boundaries, candidate hashes, test sets, repetition counts, and
recomputed scores. Those 57 episodes and the frozen input files are archived
with SHA-256 verification. Six tests additionally check that the audit detects
changed patches, wrong budgets, missing GPU repeats, injected feedback, and
extra API responses or attempts. The original 36 runtime/client/recovery tests
had already passed before launch.

The four policies are `no_report`, `one_response`, `self_review`, and `feedback`.
They use the original task packages and prompts. Sixty-seven added models retain
the 16,384-output-token cap. **Phi-4 has a separate 4,096-output-token budget**;
even that does not guarantee every task fits its context. Incompatible requests
remain unscored. Four catalog entries (`o1-mini`, `o3`, `o3-pro`, `o4-mini`)
returned HTTP 410 in both recorded connectivity passes and were not scheduled.
Gateway deployment IDs do not establish distinct underlying model weights.

Records:

- [Protocol and operating instructions](../../multi_model/README.md)
- [Frozen manifest](manifest.json) and [launch receipt](launch.json)
- [Launch checkpoint](launch-checkpoint.json) and [live local progress](progress.json)
- [Launch audit](launch-audit.json) and [verified archive receipt](launch-archive.json)
- [Completed episode archive](launch-completed-episodes.tar.gz)
- [API checks and access summary](access-summary.json)

Use `python3 -m multi_model.status` for concise local progress, or add `--models`
for counts by deployment and token budget. Full live artifacts are in
`runs/scale-20261127/`, including unsuccessful repairs,
rejected requests, patches, token usage, and GPU reports. GitHub files are a
published checkpoint; they update only when another checkpoint is pushed.
The existing Qwen run was at 748/972 total completed episodes with two active
Qwen jobs at this checkpoint. Its settings and previously completed results
were preserved. The two new evaluator containers have a seven-day maximum
lifetime and are released after their controller drains.
