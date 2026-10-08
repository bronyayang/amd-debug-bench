# GPU validation results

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
