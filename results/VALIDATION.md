# GPU validation results

## MI250 — November 10, 2026

**48/48 AMD fault cases validated; 3,888 kernel executions.**

Device: AMD Instinct MI250X/MI250 (`gfx90a`). The same 48 kernel definitions and
inputs used on MI355X were executed with PyTorch `2.9.1+rocm7.2.0.git7e1940d4`
and HIP `7.2.26015-fc0010cf6a`. The runtime now accepts gfx90a as well as gfx950;
no task mutation, known fix, or reference input was changed for MI250.

Every original and restored version passed all nine configurations. Every faulty
version matched its expected failing and non-triggering inputs over three
repetitions. All input and output-guard checks passed. All 48 packages were
exported from this MI250 run.

Evidence: `mi250-20261110-summary.json`, `mi250-20261110-evidence.tar.gz`,
`mi250-20261110/audit.json`, and `../packages/mi250/`.

The remote repair evaluator was additionally checked with a broken and restored
amd001 kernel; it rejected the former and accepted the latter. This integration
check uses a known correction and is separate from model repair results.

## MI355X — October 8, 2026

**48/48 AMD fault cases admitted; 3,888 kernel executions.**

Device: AMD Instinct MI355X, gfx950. Scheduler job 201806 completed with exit 0:0 in 00:04:38.
Each case was checked on nine configurations, three repeated launches, and healthy/faulty/restored source variants.

| Group | Cases | Admitted |
|---|---:|---:|
| buffer_addressing | 5 | 5 |
| buffer_descriptors | 2 | 2 |
| buffer_payloads | 2 | 2 |
| dpp_lane_operations | 5 | 5 |
| lane_indexing | 2 | 2 |
| lane_permutation | 7 | 7 |
| lane_uniformity | 4 | 4 |
| packed_arithmetic | 3 | 3 |
| packed_layout | 3 | 3 |
| wave_collectives | 11 | 11 |
| wave_partitioning | 2 | 2 |
| wave_scans | 2 | 2 |

All healthy/restored tests passed; every mutation matched its declared triggers and benign inputs. Inputs and output guards remained intact.
These are synthetic, compact kernels. Groups and mutation mechanisms can be related; seeds and repetitions are not additional bugs.
No LLM repair evaluation has been performed. Restored source is a known correction, not a model-generated patch.

See `CATALOG.md`, `gpu-201806-summary.json`, and `gpu-201806-evidence.tar.gz`. The earlier rejected construction attempts remain in `gpu-201795-evidence.tar.gz`.
