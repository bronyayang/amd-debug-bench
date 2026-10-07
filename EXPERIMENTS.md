# Experiment ledger

All timestamps are UTC. Append outcomes and preserve failed attempts.

| Time | Experiment | Evidence | Outcome |
|---|---|---|---|
| 2026-10-07, implementation start | Source audit and native HIP harness construction | `cases.py`, `bridge.hip.cpp`, `bench.py`; provenance records | Six controlled mutations specified; GPU validation pending. |

Each GPU run records an immutable image digest, exact source hashes, compiler
commands/version, hardware identity, worker exit codes, and per-configuration
results. A scheduler or compiler failure is not counted as a successfully
reproduced kernel correctness fault.
