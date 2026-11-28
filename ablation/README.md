# Running and inspecting the unified WaveFix experiment

**November 27 continuation:** Qwen resumed at 22:09 PST from **744/972**
completed episodes with two workers, using the recorded `qwen-transport-r4`
allowance. The existing c11-23 container passed renewed environment checks
and 198 GPU invocations. Sonnet and GPT remain complete. See
[the restart record](../results/ablation-mi250-20261118/STATUS-20261127.md).
Inspect live progress and processes before assuming the run is still active.
Processes launched outside the restricted sandbox must be inspected in that
same execution context; sandbox process visibility is not a liveness check.

**November 26 check:** 735/972 completed and audited. Sonnet and GPT are both
complete; only Qwen remains. Direct inspection confirms the R3 processes and
c11-23 evaluator are alive. Qwen encounters API timeouts/incomplete streams;
the queue advances under its existing retry policy. See
[the dated checkpoint](../results/ablation-mi250-20261118/STATUS-20261126.md).

**Current launch, November 23 at 16:20 PST:** resumed on **c11-23 devices 0–3**
from the audited **511/972** checkpoint, using `replacement-evaluator-r3`.
The new isolated container is `wavefix-ablation-20261123-r3`. See
[the launch record](../results/ablation-mi250-20261118/launch-r3.json),
[replacement validation](../results/ablation-mi250-20261118/evaluator-r3/hardware.json),
and [the preserved stopped checkpoint](../results/ablation-mi250-20261118/STATUS-20261120.md).
Check current processes and progress; a launch record does not establish
continued liveness. c11-08 still lacks its AMD driver and is not used.

The frozen experiment previously resumed November 19 at 19:35 UTC on c11-08
from the 129/972-episode checkpoint, using `independent-queues-r2`. See
[the launch record](../results/ablation-mi250-20261118/launch-r2.json) and
[the earlier audited checkpoint](../results/ablation-mi250-20261118/STATUS-20261119.md).
See [the plan](PLAN.md),
[the work log](../results/ablation-mi250-20261118/WORK_LOG.md), and
[the current result table](../results/ablation-mi250-20261118/evaluation/README.md).

When active, the local supervisor runs on the workstation, with Gateway credentials
inherited from the existing environment. The current evaluator uses the isolated
`wavefix-ablation-20261123-r3` container on cached MI250 node c11-23, devices 0–3.
The earlier c11-23 container was removed after the stopped-run audit to release
that node for queued work. Recheck allocation and availability before any
future recreation; the remote workspace and saved evidence are preserved.
Its workspace is
`/mnt/groupstorage/primus-safe-k8s/shijyang/wavefix-ablation-20261118`.

From the repository root, these commands only read saved experiment evidence
and regenerate derived reports; they make no model calls:

```bash
python3 -m ablation.report
python3 -m ablation.audit
```

After the full schedule completes, require a complete artifact audit with:

```bash
python3 -m ablation.audit --require-complete
```

Inspect `results/ablation-mi250-20261118/supervisor.json`,
`runs/ablation-mi250-20261118/progress.json`, and the run's `console.log` for
status. A supervisor's `running` record alone is not proof of liveness; check
its process and recent artifact timestamps. Completed scores are based on
actual saved final reports. Reports distinguish scheduled, completed, and
fully matched task subsets. Never count unattempted cells as failed repairs.

To resume after resolving an infrastructure problem, first verify that no old
supervisor, model call, or GPU request is still active. After the November 27
recovery is prepared, run `python3 -m ablation.resume_r4 supervise` from a
network-enabled execution context. The file lock
prevents concurrent supervisors; the frozen manifest rejects changed inputs.
Saved responses and completed outcomes are reused, including failed repairs.
An `inflight` API journal deliberately blocks replay if the original request's
completion/billing is uncertain. Do not delete it to force a fresh sample.

`ablation/experiment.py`, `runner.py`, and `suite.py` define the frozen scored
protocol. `report.py` and `audit.py` only analyze saved artifacts. Old
`challenge/` and 72-task experiment implementations remain unchanged.

The Qwen delivery amendment uses `python3 -m ablation.monitor
--transport-recovery` after preparation with `python3 -m ablation.recover
--prepare-only`. The latter is a one-time operation after the original driver
has stopped; its archived journals and ledger must never be overwritten.
This was the original amendment; its exhausted retries are superseded by the
November 19 `independent-queues-r2` ledger. Do not rerun preparation to silently
reset retries.

The new adapter uses two workers per model and continues other episodes after
an API transport failure. Three consecutive transport-failed episodes pause
only that model; GPU/integrity failures stop all new work. API failures remain
unscored. The replacement evaluator is on c11-08, devices 0–3, with the same
image and shared workspace; see `results/ablation-mi250-20261118/evaluator-r2/`.
The original c11-23 commands stay in the frozen manifest for provenance, while
the recovery ledger records the actual replacement commands. Verify live
processes and the newest progress timestamps rather than relying on this note
as proof of liveness or availability. That R2 host is superseded by R3 above.
The supervisor releases its verified-idle container on either completed or
stopped exit, preserving persistent evidence.

R3 preserves all 7,212 immutable episode artifacts at preparation and archives
four replaceable canonical GPU transport-error reports. New numbered GPU
attempts append without overwriting older logs. It records a new bounded API
transport allowance for pending requests; restarting never resets that allowance.
Both prior recovery sources and ledgers remain unchanged. See `recovery-r3.json`
and `recovery-r3-evidence.tar.gz` under the results directory. The replacement
passed 14 healthy/faulty checks (486 invocations) before scored continuation.
