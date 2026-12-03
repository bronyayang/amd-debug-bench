# Absolute MI250 GPU latency

Absolute times are derived from the completed November 29 measurements. No model or GPU runs were repeated, and the original timing artifacts are unchanged.

For each task/source pair, take the geometric mean of the recorded per-configuration median working and repair times, after dividing microseconds by 1,000. Then take the geometric mean across the successful episodes in the reported cell. Configurations have equal weight within a task; episodes have equal weight within a cell. Identical task/source pairs reuse their original measurement. This exactly matches the ratio aggregation: repair geometric mean / working geometric mean equals the existing ratio.

The timings cover the complete GPU operation on benchmark inputs, including all kernel stages and operation-internal initialization. They exclude model inference, compilation, allocation, CPU submission, graph construction, and validation. Different model/policy cells contain different successful task subsets; `common_tasks.csv` uses the previously reported per-policy intersections across all seven deployments.

| Group | Successful episodes | Working (ms) | Repair (ms) | Repair/working |
| --- | ---: | ---: | ---: | ---: |
| compact | 1205 | 0.00170 | 0.00171 | 1.007 |
| operator | 518 | 0.01248 | 0.01161 | 0.931 |
| pipeline | 168 | 0.01183 | 0.01258 | 1.063 |
| all | 1891 | 0.00349 | 0.00346 | 0.990 |

| Deployment | Policy | Successful tasks | Working (ms) | Repair (ms) |
| --- | --- | ---: | ---: | ---: |
| Claude-Sonnet-5-5 | no_report | 81 | 0.00380 | 0.00371 |
| Claude-Sonnet-5-5 | one_response | 80 | 0.00384 | 0.00384 |
| Claude-Sonnet-5-5 | self_review | 81 | 0.00380 | 0.00373 |
| Claude-Sonnet-5-5 | feedback | 81 | 0.00380 | 0.00364 |
| gpt-5.5 | no_report | 80 | 0.00384 | 0.00390 |
| gpt-5.5 | one_response | 81 | 0.00380 | 0.00375 |
| gpt-5.5 | self_review | 80 | 0.00371 | 0.00374 |
| gpt-5.5 | feedback | 81 | 0.00380 | 0.00374 |
| Kimi-K3.1-Pro | no_report | 80 | 0.00376 | 0.00381 |
| Kimi-K3.1-Pro | one_response | 81 | 0.00380 | 0.00384 |
| Kimi-K3.1-Pro | self_review | 81 | 0.00380 | 0.00380 |
| Kimi-K3.1-Pro | feedback | 81 | 0.00380 | 0.00382 |
| GPT-oss-20B | no_report | 59 | 0.00309 | 0.00310 |
| GPT-oss-20B | one_response | 65 | 0.00340 | 0.00347 |
| GPT-oss-20B | self_review | 66 | 0.00345 | 0.00352 |
| GPT-oss-20B | feedback | 74 | 0.00350 | 0.00358 |
| gemini-3.8-flash | no_report | 36 | 0.00225 | 0.00218 |
| gemini-3.8-flash | one_response | 58 | 0.00269 | 0.00253 |
| gemini-3.8-flash | self_review | 67 | 0.00330 | 0.00310 |
| gemini-3.8-flash | feedback | 75 | 0.00355 | 0.00336 |
| DeepSeek-V4-Pro | no_report | 47 | 0.00293 | 0.00289 |
| DeepSeek-V4-Pro | one_response | 47 | 0.00295 | 0.00290 |
| DeepSeek-V4-Pro | self_review | 61 | 0.00335 | 0.00334 |
| DeepSeek-V4-Pro | feedback | 78 | 0.00375 | 0.00372 |
| Claude-Haiku-4-5 | no_report | 44 | 0.00295 | 0.00292 |
| Claude-Haiku-4-5 | one_response | 30 | 0.00253 | 0.00249 |
| Claude-Haiku-4-5 | self_review | 50 | 0.00351 | 0.00347 |
| Claude-Haiku-4-5 | feedback | 66 | 0.00311 | 0.00304 |

All four input hashes match the original completion receipt. All 16,373 configuration ratios, 1,690 source ratios, 28 deployment/policy aggregate ratios, 28 common-task aggregate ratios, group ratios, and the pooled ratio reproduce the saved analysis within relative tolerance 1e-12.

Reproduce with `python3 -m performance.absolute` from the repository root. CSV values retain full precision; the tables display five decimal places in milliseconds (0.01 microsecond). Displayed rounding can slightly alter a ratio recomputed from the printed values.
