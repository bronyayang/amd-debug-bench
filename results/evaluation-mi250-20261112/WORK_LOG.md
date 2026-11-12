# Work log

- 2026-11-12: Re-read cached MI250 access; c20-23 had no KFD processes at inspection. Preserved unrelated containers.
- Verified frozen packages and source hashes against a5fdf00. Created the experiment manifest before scored calls.
- Staged new isolated workspace `/mnt/groupstorage/primus-safe-k8s/shijyang/amd-debug-evaluation-20261112` and worker container of the same name.
- Six-device memory/version/header preflight passed. Healthy amd065 passed all inputs on GPU 0; healthy amd001 passed all inputs on the other five selected devices.
- Three API-only READY preflights passed at the configured 16,384 cap. No benchmark task appeared in preflight.
- 22:30 UTC: Started the frozen suite. Patches, visible reports, hidden scoring and API call records retained in `runs/evaluation-mi250-20261112`.
- Local checks: all 67 tests passed, including four new tests for identical-request retry, bounded transport failure, retaining failed GPU executions, and score denominators.
