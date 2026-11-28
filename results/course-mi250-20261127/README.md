# WaveFix seven-model course evaluation

**Completed November 28, 2026 at 03:02 Pacific (11:02 UTC): 2,268/2,268 episodes,
324 for each of seven models, with 81 per information condition.** There are no
unscored cells or terminal controller errors. The final audit passed for all
1,620 added-model episodes and 55,983 GPU test invocations; the 648 selected
original-model episodes are reused. Both remaining evaluator containers were
released at 11:02 UTC, and the observer completed its final audit and exited
normally at 11:07 UTC. No evaluation controller is still running.

See [the completion record](completion.json), [final audit](monitoring/final-course-audit.json),
and [cleanup receipt](cleanup.json). Completion includes unsuccessful repairs;
success counts must be analyzed separately for the four information conditions.
Do not restart the finished run, withdrawn Qwen queue, or old full-catalog sweep.

The current comparison contains **seven models × 81 tasks × four information
conditions = 2,268 episodes** on MI250. It reuses the completed Sonnet/GPT-oss
results and includes five selected models from the stopped catalog sweep.
On November 28, the user withdrew `Qwen3.8-Flash-Next` after observing its slow,
mostly empty responses and unclear deployment identity. Its 122 completed
episodes and two interrupted requests remain historical evidence; they are
excluded from the current comparison. A fresh Gateway catalog check found no
standard Qwen chat/coding checkpoint to substitute. See the
[withdrawal records](qwen-removal-20261128/README.md) and [current panel](panel.json).
The model selection changed after observing results; original frozen manifests
remain intact. No new tasks,
information conditions, hardware architectures, or repair budgets are introduced.

The original eight-model panel launched November 28, 2026 at **07:35 UTC** (November 27, 23:35 PST), supervisor
78914 and driver 78933. Initial process checks confirmed all five addition queues
active, ten episodes in flight, and the original Qwen controller still running.
The adoption audit passed for all 97 reused episodes and 4,476 GPU invocations;
15 targeted tests passed for preservation, transport budgets, and scheduling.
Source commit: `7686659`. See [the latest saved checkpoint](status.json); verify
live processes before treating any saved status as current.

| Gateway deployment | Source | Scheduled episodes |
|---|---|---:|
| `Claude-Sonnet-5-5` | Original experiment | 324 |
| `GPT-oss-20B` | Original experiment | 324 |
| `gpt-5.5` | Course continuation | 324 |
| `gemini-3.8-flash` | Course continuation | 324 |
| `DeepSeek-V4-Pro` | Course continuation | 324 |
| `Kimi-K3.1-Pro` | Course continuation | 324 |
| `Claude-Haiku-4-5` | Course continuation | 324 |
| **Total** | | **2,268** |

These deployments were selected after the pilot for a manageable course scope,
coverage across model families, compatibility with the standard token budget,
and usable endpoints. This is not a blind sample of models. Gateway IDs are
deployment labels and do not independently establish underlying model weights.

The conditions remain `no_report`, `one_response`, `self_review`, and `feedback`.
All seven retain a 16,384-output-token limit, provider defaults, identical task
packages and prompts, and three GPU executions per test. Models receive no web
search tools or held-out-test feedback. Scoring and request journaling are
unchanged. Interrupted calls consume the original transport allowance; unknown
usage and possible billing are retained, and no additional attempts are granted.

## Capacity and execution

Direct SSH checks used the cached MI250 inventory, without a Conductor refresh.
Of 69 cached enabled nodes checked, 41 were reachable and 16 showed idle GPUs.
Workload inspection found only three with no visible GPU-capable containers or
KFD users: c06-33, c20-08, and c05-43. c20-08 is already assigned to separate MPO
work, leaving **two additional apparently unassigned candidates**. These checks
are observations, not reservations or full HIP-capacity validation.

The course run used the two existing, validated evaluator containers, now released:

| Node | GPU slots | Work |
|---|---|---|
| c11-08 | 0–3 | Five added models |
| c11-23 | 4–7 | Five added models |

The additions allow **ten concurrent episodes, at most two per model**, sharing
eight GPU test slots. The two retained containers were checked against their
exact IDs and pinned image, with only their idle `sleep` processes remaining
before reuse. The controller also checks all evaluator device identities at
startup. This fits the workers already prepared; no additional nodes are taken.
Do not infer comparative kernel timings from concurrent correctness evaluation.

## Preserved work and records

The stopped parent run retains all **1,173 completed episodes**. Only the five
selected additions are copied to `runs/course-mi250-20261127/`: **97 completed
episodes** plus their partial histories. The course schedule has 1,620 cells,
leaving 1,523 after those reused completions. Three interrupted calls in selected
histories are closed as cancellation errors in the new copies only. Their
original records remain in the parent and adoption archive. Hashes preserve
every original selected artifact and copied immutable record.

The original run stays in `runs/ablation-mi250-20261118/`. Its two completed model
grids are reused. Qwen was stopped at 08:37 UTC, and its exact idle container was
removed at 08:38 UTC while preserving the mounted workspace. Completed failures
and empty responses are retained. The old sweep and withdrawn Qwen queue remain
stopped; do not resume either.

- [Capacity observations](capacity.json) and [workload inspection](idle-workloads.json)
- [Retained-worker identity check](retained-workers.json)
- [Parent stop receipt](../scale-20261127/course-scope-stop/stop.json)
- [Frozen protocol](manifest.json) and [adoption ledger](adoption.json)
- [Launch receipt](launch.json), [live addition progress](progress.json), and [audit](audit.json)
- [Overnight monitoring and ETA](monitoring/README.md) and [live health](monitoring/health.md)

```bash
python3 -m multi_model.panel
python3 -m multi_model.course audit
```

Status combines the seven selected models, without resampling either run. The
old `multi_model.course status` command describes the historical eight-model
definition; use `multi_model.panel` for the current scope. Saved
progress does not establish process liveness. Verify the supervisor/driver before
restarting. The supervisor releases only its exact two evaluator containers once
all issued work drains. API credentials remain solely in the local controller
environment. GitHub records update when a checkpoint is pushed.
