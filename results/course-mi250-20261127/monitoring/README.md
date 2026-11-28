# Overnight course-run monitoring

**Completed normally at 11:07 UTC on November 28.** The observer saw all
2,268 selected episodes finish, audited the 1,620 added-model episodes, and
exited with status zero. No incident log was produced. An inactive service is
expected after this successful completion; do not restart it. See
[finished.json](finished.json) and [the final audit](final-course-audit.json).

**Current scope, November 28, 08:37 UTC:** the user withdrew Qwen. Monitoring now
covers the **seven-model, 2,268-episode panel** in [panel.json](../panel.json).
The two selected original models are complete, so their stopped historical
controller and the released Qwen container are not required for current health.
The other five model queues and their two evaluator containers are unchanged.
Original eight-model history below is preserved; new snapshots carry the current
panel hash and explicitly list the withdrawn model. The original 36-hour
monitoring deadline is retained.

**Output-quality finding, November 28, 07:57 UTC:** the infrastructure health
checks do not establish that a model is producing usable code. Qwen's latest
12 completed episodes contained 26 completed API responses; all 26 returned
empty final content after the Gateway reported all 16,384 completion tokens as
reasoning, with `finish_reason=length`. Median API latency was about five
minutes. The [recorded diagnosis](../qwen-budget-diagnosis.json) distinguishes
this budget-exhaustion behavior from a GPU or controller outage. Across the
114 completed Qwen episodes then inspected, 211 of 224 saved proposals were
empty. Frozen results and settings remain intact; testing different reasoning
settings would be a separate diagnostic/condition.

Initially the user requested health monitoring of the **12 concurrent episodes across
eight models**, including Qwen. The observer now checks each unfinished selected
queue and the two retained evaluator containers on two MI250 nodes. It does not
expand the model panel or use other hardware.

The `wavefix-course-monitor-20261127.service` user service checks every **five
minutes**, for up to **36 hours** from its recorded launch, and exits earlier
when both schedules are resolved and the final course audit passes. Systemd
restarts the observer if it crashes. The launch receipt records the fixed
deadline, so restarting the observer cannot silently extend this period.

Checks cover controller process identity, progress heartbeat, per-model arrivals,
active request ages, episode artifact activity, paused models, recorded episode
errors, SSH reachability, exact container image/running state, driver presence,
visible GPU status, container OOM flags, and local/shared disk capacity. They
use ordinary process, Docker, sysfs, and rocm-smi queries. They do not run extra
GPU tests or inspect `amdgpu_vm_info`.

A request exceeding 15 minutes or an episode without artifacts for 20 minutes
is flagged for attention; a model with active work but no completion for 30
minutes is also flagged. Qwen's ordinary slow responses are not killed. A
completed model is healthy with no active requests, and containers released by
completed schedules do not count as failures.

The existing runners perform their bounded transport retries and pause/stop on
exhaustion or infrastructure errors. **The observer does not restart evaluation
controllers, submit API requests, reset budgets, alter journals, or resample
completed results.** Incidents are recorded locally, not sent as chat/email
notifications. A serious failure may still require investigation.

- [Live health summary](health.md) and [full current check](health.json)
- [Progress and ETA history](history.jsonl)
- `alerts.jsonl`: created when a check finds an issue
- [Service launch receipt](launch.json)
- `finished.json`: completion or end of the monitoring window

The ETA uses each model's completion arrivals over the most recent hour (or
since its current launch, if shorter). Completions adopted from the stopped
sweep are excluded from post-launch throughput. The slowest unfinished model
sets the overall estimate. Estimates require at least five minutes and two
recent completions; task difficulty and endpoint speed can change them.

The first live check at **07:49 UTC on November 28** found all workers healthy,
1,005/2,592 completed, 12 active, and no reported episode errors or paused models.
At that point the projected remaining times were about 1.3 hours for Haiku,
2 hours for GPT/DeepSeek/Kimi, 6.1 hours for Gemini, and 21.2 hours for Qwen.
These are throughput projections, not finish-time guarantees.

```bash
systemctl --user status wavefix-course-monitor-20261127.service
journalctl --user -u wavefix-course-monitor-20261127.service --since '1 hour ago'
python3 -m multi_model.watch once
```

The live files update locally every poll. GitHub contains the last pushed
checkpoint. Reading either does not by itself establish that the service is
still alive; inspect its PID/service state and snapshot timestamp.
