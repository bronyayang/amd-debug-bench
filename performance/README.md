# Matched MI250 repair latency

This module measures the GPU latency metric in the WaveFix course report.
It does not call a model or change completed repair scores. The fixed scope
is the successful selected sources from the seven-model, four-condition
evaluation: 1,891 episodes, or 1,690 distinct task/source pairs.

The experiment records are in
[`results/performance-mi250-20261129`](../results/performance-mi250-20261129).
Read its `STATUS.md` before running commands. Its owned MI250 container and
image are identified in `container.json`; no other container is managed here.

## Evidence and analysis

The published `stage.tar.gz` preserves task/reference code and every selected
source before timing. `manifest-calibration.json` and
`calibration-controls.tar.gz` preserve the initial working-only calibration.
`final-timer.tar.gz`, `manifest.json`, and `final-timer-hashes.json` identify
the calibrated timer and batch schedule actually used. Reporting code can
evolve after measurement; the executed timer remains archived.

`measurements.tar.gz` contains the final controls, source-dispatch probes,
every paired timing sample and correctness check, source-level completion
records, and the reused compiler-cache receipt. Driver logs and occupancy
receipts are outside that archive in the experiment directory. All ratios
are recomputed from raw samples; incomplete measurements retain their
denominators and reasons.

To reproduce analysis without a GPU or model API, from the repository root:

```bash
mkdir -p runs/performance-mi250-20261129/collected
tar -xzf results/performance-mi250-20261129/measurements.tar.gz \
    -C runs/performance-mi250-20261129/collected
python3 -m performance.analyze
python3 -m performance.report  # requires matplotlib and numpy
```

The source manifest connects each measurement to all original model/condition
episodes that selected those exact bytes. The analyzer also joins the saved
lexical patch analysis. No new model decisions or hidden-test feedback enter
the performance experiment.

## Measurement sequence

The actual sequence was preparation, staging, cache reuse, working-only
calibration controls, batch-size freezing, final controls, source/timer probes,
and repaired-source measurement. See `PLAN.md` for the timing and rejection
rules. The final run uses the same pinned image and `bench.compile_candidate`
recipe as correctness evaluation. Cache keys include source, bridge, compiler,
architecture, optimization flag, and row width; libraries are copied into a
new cache rather than modifying historical evidence.

`performance.cluster` contains the recorded node-specific controller.
`performance.status` only reads current results and occupancy. Do not start
duplicate controllers or rerun the completed correctness evaluation. To run
on another machine, explicitly prepare a new experiment directory, directly
check current MI250 occupancy, and record the new environment and controls.

These measurements include all GPU stages and operation-internal copies or
zeroing. They exclude compilation, allocations, graph construction, CPU
submission, and checks. Warm fixed-input timings against authored working
code are not production throughput or comparison with optimized libraries.
