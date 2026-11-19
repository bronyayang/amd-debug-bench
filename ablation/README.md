# Running and inspecting the unified WaveFix experiment

The experiment is frozen. At the November 19 progress check it was stopped at
129/972 episodes after exhausted Qwen transport retries; see the
[audited status checkpoint](../results/ablation-mi250-20261118/STATUS-20261119.md).
See [the plan](PLAN.md),
[the work log](../results/ablation-mi250-20261118/WORK_LOG.md), and
[the current result table](../results/ablation-mi250-20261118/evaluation/README.md).

The local supervisor runs on the workstation, with Gateway credentials inherited
from the existing environment. The evaluator uses the isolated
`wavefix-ablation-20261118` container on cached MI250 node c11-23, devices 0–3.
The idle container was removed November 19 after the stopped-run audit to
release the node for queued work. Recheck allocation and availability before
recreating it; the remote workspace and saved evidence are preserved.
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
supervisor, model call, or GPU request is still active. Then run the same
`python3 -m ablation.monitor` from the unchanged source tree. The file lock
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
Ordinary resumes after this amendment should include `--transport-recovery`.
