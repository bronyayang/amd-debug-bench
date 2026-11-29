# MI250 repair latency results

Measured 1891/1891 successful selected episodes, covering 1690/1690 distinct task/source pairs.

Original repair scores are unchanged. No new model requests were made. See [the frozen protocol](../PLAN.md) and [the manifest](../manifest.json).

Episode-weighted geometric mean repair/working ratio: 0.9901; median: 1.0006. Ratios above one are slower.
Above 1.1×: 90; above 2×: 9; above 5×: 0.

| Model | Condition | Eligible | Measured | Geo. mean | Common tasks | Common geo. mean |
|---|---|---:|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | no_report | 81 | 81 | 0.9771 | 15 | 1.0098 |
| Claude-Sonnet-5-5 | one_response | 80 | 80 | 0.9993 | 18 | 0.9689 |
| Claude-Sonnet-5-5 | self_review | 81 | 81 | 0.9805 | 32 | 1.0018 |
| Claude-Sonnet-5-5 | feedback | 81 | 81 | 0.9592 | 58 | 0.9746 |
| GPT-oss-20B | no_report | 59 | 59 | 1.0036 | 15 | 1.0203 |
| GPT-oss-20B | one_response | 65 | 65 | 1.0220 | 18 | 1.0062 |
| GPT-oss-20B | self_review | 66 | 66 | 1.0200 | 32 | 1.0308 |
| GPT-oss-20B | feedback | 74 | 74 | 1.0229 | 58 | 1.0078 |
| gpt-5.5 | no_report | 80 | 80 | 1.0144 | 15 | 0.9878 |
| gpt-5.5 | one_response | 81 | 81 | 0.9860 | 18 | 0.9756 |
| gpt-5.5 | self_review | 80 | 80 | 1.0070 | 32 | 0.9352 |
| gpt-5.5 | feedback | 81 | 81 | 0.9849 | 58 | 0.9920 |
| gemini-3.8-flash | no_report | 36 | 36 | 0.9703 | 15 | 1.0073 |
| gemini-3.8-flash | one_response | 58 | 58 | 0.9422 | 18 | 0.9485 |
| gemini-3.8-flash | self_review | 67 | 67 | 0.9388 | 32 | 0.9113 |
| gemini-3.8-flash | feedback | 75 | 75 | 0.9456 | 58 | 0.9643 |
| DeepSeek-V4-Pro | no_report | 47 | 47 | 0.9865 | 15 | 1.0050 |
| DeepSeek-V4-Pro | one_response | 47 | 47 | 0.9827 | 18 | 0.9717 |
| DeepSeek-V4-Pro | self_review | 61 | 61 | 0.9970 | 32 | 1.0062 |
| DeepSeek-V4-Pro | feedback | 78 | 78 | 0.9924 | 58 | 0.9895 |
| Kimi-K3.1-Pro | no_report | 80 | 80 | 1.0135 | 15 | 1.0046 |
| Kimi-K3.1-Pro | one_response | 81 | 81 | 1.0097 | 18 | 1.0015 |
| Kimi-K3.1-Pro | self_review | 81 | 81 | 0.9997 | 32 | 1.0051 |
| Kimi-K3.1-Pro | feedback | 81 | 81 | 1.0044 | 58 | 1.0012 |
| Claude-Haiku-4-5 | no_report | 44 | 44 | 0.9923 | 15 | 1.0045 |
| Claude-Haiku-4-5 | one_response | 30 | 30 | 0.9867 | 18 | 0.9725 |
| Claude-Haiku-4-5 | self_review | 50 | 50 | 0.9891 | 32 | 0.9752 |
| Claude-Haiku-4-5 | feedback | 66 | 66 | 0.9761 | 58 | 0.9687 |

Conditional means use different solved subsets. Common-task means use the intersection across the seven models separately for each condition. Neither is a production-throughput estimate.

The CDF counts each distinct task/source pair once. Episode tables reuse identical-source measurements. Task ratios give configurations equal weight and model summaries give tasks equal weight.

Configurations: 16373/16373 accepted; 0 blocks required the single allowed drift repeat. Unavailable sources: 0; all are enumerated in metrics.json.

## Reproduction

```bash
# Unpack the published raw records into the collected-data directory first.
python3 -m performance.analyze
python3 -m performance.report  # requires matplotlib and numpy
```

`metrics.json` contains all aggregates, common-task IDs, unavailable sources, controls, and lexical-feature breakdowns. `episodes.csv`, `unique-sources.csv`, and `configurations.csv` preserve denominators and absolute microseconds. `examples.json` links the manually inspected patches to every timed configuration.

Warm original-input timings exclude compilation, allocation, CPU submission, and validation. The authored working source is not assumed optimal. Numerical checks do not prove race freedom. Lexical instruction removal is descriptive and is not a controlled causal treatment.
