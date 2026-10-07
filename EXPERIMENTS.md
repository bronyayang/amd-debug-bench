# Experiment ledger

All timestamps are UTC. Append outcomes and preserve failed attempts.

| Time | Experiment | Evidence | Outcome |
|---|---|---|---|
| 2026-10-07, implementation start | Source audit and native HIP harness construction | `cases.py`, `bridge.hip.cpp`, `bench.py`; provenance records | Six controlled mutations specified; GPU validation pending. |
| 2026-10-07, local construction | Build all candidate/control source sets | Initial `build` assertion, followed by corrected successful build | Caught an overbroad inverse string replacement in amd002; fixed reversal to use the edit span. No GPU execution involved. |
| 2026-10-07, local checks | Python compilation, shell syntax, all six mutation/control audits | `results/local-checks.json` | Source controls and visible/withheld/dormant test definitions pass. These are local checks, not HIP compilation or GPU validation. |
| 2026-10-07 06:58--07:07 | SPUR access attempts | Existing interactive session stalled; fresh session exited; bounded verbose retry authenticated to `crsuse2-slog-003.crusoe.amd.com` then reported `Timeout, server ... not responding` | Infrastructure access failure. No GPU job submitted. Archive transfer was attempted but completion could not be confirmed. |
| 2026-10-07, before 07:07:31 | Read-only MI300 fallback check | `Connection timed out during banner exchange`; port 2222 | No remote command or GPU workload ran. |

Each GPU run records an immutable image digest, exact source hashes, compiler
commands/version, hardware identity, worker exit codes, and per-configuration
results. A scheduler or compiler failure is not counted as a successfully
reproduced kernel correctness fault.
