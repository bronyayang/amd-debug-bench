# Work log

- 2026-11-12: Re-read cached MI250 access; c20-23 had no KFD processes at inspection. Preserved unrelated containers.
- Verified frozen packages and source hashes against a5fdf00. Created the experiment manifest before scored calls.
- Staged new isolated workspace `/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-evaluation-20261112` and worker container of the same name.
- Six-device memory/version/header preflight passed. Healthy amd065 passed all inputs on GPU 0; healthy amd001 passed all inputs on the other five selected devices.
- Three API-only READY preflights passed at the configured 16,384 cap. No benchmark task appeared in preflight.
- 22:30 UTC: Started the frozen suite. Patches, visible reports, hidden scoring and API call records retained in `runs/evaluation-mi250-20261112`.
- Local checks: all 67 tests passed, including four new tests for identical-request retry, bounded transport failure, retaining failed GPU executions, and score denominators.
- Operator baseline completed: 72/72 final repairs, 68 first-attempt repairs; no API errors or hidden-test failures. The unchanged run proceeds to L1 and then reference condition.
- November 13 continuation: previous process was no longer running. It retained 96 completed repairs, 14 API-error episodes, five evaluator-error episodes, and six incomplete directories. Errors were URLError/timeout and SSH transport failures; they are not kernel-repair failures. The 12-hour container had exited normally.
- Rechecked cached c20-23 directly: no KFD processes, all selected devices about 25.15 GiB free. Restarted only the existing evaluation container. All version/header/memory and six-device probes passed again; three API-only Gateway preflights passed.
- Preserved the 25 interrupted/error episode directories under `runs/evaluation-mi250-20261112/recoveries/resume-20261113`. Recovery ledger and adapter are recorded. Existing responses and executed test reports are reused, including unsuccessful attempts. Only missing API responses or remote-error tests are retried. Six incomplete requests carry conservative unknown-billing records.
- Added durable pre-send API journals and an infrastructure circuit breaker in the recovery adapter. These change transport recovery only; benchmark, prompts, attempt budget and correctness criteria are unchanged. All 71 local tests passed.
