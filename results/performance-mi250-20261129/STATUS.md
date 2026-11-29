# Completed MI250 latency experiment

Completed November 29, 2026. All **1,690/1,690** distinct task/source pairs,
representing **1,891/1,891** successful selected episodes, were measured.
All **16,373/16,373** configurations passed the timing-phase numerical and
guard checks and the paired-baseline drift rule. No measurement was excluded,
no process failed, and no drift repeat was needed.

The measurement phase took 34.4 minutes on four MI250 GPU workers. The 81-task
calibration and final self-comparison controls passed, as did the source and
doubled-operation probes. Independent raw-sample analysis passed. No model
requests were made and no original functional scores were changed.

The exact owned GPU container was stopped and removed after all workers
exited and evidence was collected. See `release.json`; the mounted workspace
and all experiment records are preserved. **Do not restart this completed
controller.** `python3 -m performance.status` now reads the saved completion
record without contacting a node.

- [Measured results and reproduction](analysis/README.md)
- [Frozen protocol](PLAN.md)
- [Completion receipt and artifact hashes](completion.json)
- [Execution and analysis modules](../../performance/README.md)

The raw timing archive is `measurements.tar.gz`. Original repair sources are
in `stage.tar.gz`; final timing settings are in `manifest.json` and
`final-timer.tar.gz`. Calibration evidence is retained separately.
