# Matched MI250 kernel-performance experiment

The user requested running every metric described in the report. This is a
new post-evaluation experiment. The completed 2,268 repair episodes, model
outputs, scores and frozen definitions are unchanged. No model calls are made.

## Scope and measurement

- Time all 1,891 successful selected submissions across the existing seven
  models and four conditions. Deduplicate only byte-identical source within
  the same task: 1,690 distinct task/source pairs. Do not time failed repairs.
- Use all original visible and hidden configurations and the original
  independent CPU references, input layouts, guards and tolerances.
- Compare each repair to that task's working implementation on the same
  MI250 GPU in the original pinned image, with the original `-O2` compilation.
- Capture 1--64 serial complete operations in a HIP graph. A working-code-only
  calibration fixes the batch size for each configuration, targeting 200 us
  (`max(1, min(64, floor(200 / working_us)))`). The repair and working code
  always use the same frozen batch size. Measure graph replay using GPU events
  and divide by that size. This includes every kernel and any
  operation-internal zeroing/copy, while excluding compilation, allocations,
  CPU launch submission, graph construction and numerical checks.
- Warm the captured operation for at least 100 ms before each phase, then
  record 15 event samples. Execute phases working/repair/repair/working.
  Compare medians of the 30 repair and 30 working samples per configuration.
- Check the original reference and guards after every phase. Require stable
  output hashes across each source's two phases. Timing-eligibility failures
  are recorded separately and do not change the original functional scores.
- Reject a timing block if its working-code medians differ by more than 10%.
  Repeat that complete block once; preserve both attempts and use the second
  block, without selecting the fastest outcome. Do not retry correctness
  failures as timing noise. Report unresolved drift or measurement errors.

## Controls, isolation and aggregation

Before full measurement, run working-code-versus-itself controls on all 81
tasks. The initial 64-operation controls calibrate batch sizes: the serial
radix top-k working implementation makes a fixed batch unnecessarily long.
Retain that calibration run and repeat the controls with the final batch
schedule. Also check that loading faulty code alongside working code retains
its expected failures, and that executing an operation twice takes about twice
the measured time. Freeze the implementation before measuring model repairs.

Use the idle, directly checked c11-08 MI250 node, four serialized GPU workers
(0, 2, 4, 6), one whole task per worker at a time. Only the exact new
`wavefix-performance-20261129-c11-08` container is owned by this experiment.
The old correctness controllers and monitor remain stopped. No MI350 work,
Conductor discovery, GPU reset, or debugfs inspection is involved.

For each task/source pair, take the geometric mean of its per-configuration
repair/working latency ratios. For each model/condition, aggregate task ratios
with equal weight per successful task, and report the measured denominator.
Ratios above one indicate slower repaired code. Report medians/distributions,
the share above 1.1x/2x, task-group breakdowns, and MFMA-removal examples.
Different models solve different subsets; provide a common-task comparison
for cross-model interpretation rather than treating conditional means as a
speed ranking. Report absolute microseconds alongside ratios for examples.

These are warm repeated timings on the benchmark's original, often small
inputs. They are not production-throughput measurements or comparisons to
optimized vendor libraries. The working implementation is not assumed optimal.
