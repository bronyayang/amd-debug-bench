# WaveFix final seven-model analysis

Complete selected panel: 2,268 episodes; 81 per model and condition. No new model or GPU calls.

| Model | No report | One response | Self-review | Feedback |
|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | 81/81 (100.0%) | 80/81 (98.8%) | 81/81 (100.0%) | 81/81 (100.0%) |
| GPT-oss-20B | 59/81 (72.8%) | 65/81 (80.2%) | 66/81 (81.5%) | 74/81 (91.4%) |
| gpt-5.5 | 80/81 (98.8%) | 81/81 (100.0%) | 80/81 (98.8%) | 81/81 (100.0%) |
| gemini-3.8-flash | 36/81 (44.4%) | 58/81 (71.6%) | 67/81 (82.7%) | 75/81 (92.6%) |
| DeepSeek-V4-Pro | 47/81 (58.0%) | 47/81 (58.0%) | 61/81 (75.3%) | 78/81 (96.3%) |
| Kimi-K3.1-Pro | 80/81 (98.8%) | 81/81 (100.0%) | 81/81 (100.0%) | 81/81 (100.0%) |
| Claude-Haiku-4-5 | 44/81 (54.3%) | 30/81 (37.0%) | 50/81 (61.7%) | 66/81 (81.5%) |

Numbers are selected-final-submission success, not pooled pass@1. All conditions retain the same operation contract.

## Reproduction

`python3 -m multi_model.analyze_course` reads the two preserved runs and regenerates this directory.
The script checks task and package hashes, exact requests, final scores, complete cell coverage, and agreement with completion.json.
`python3 -m multi_model.plot_course` generates the paper figures and tables from metrics.json (requires matplotlib).

- `episodes.csv`: per-episode scores, failures, recovery, tokens, and evidence paths.
- `metrics.json` and `breakdown.csv`: model/condition, scope, implementation group, and raw mechanism-family summaries.
- `patches.csv`: lexical source comparisons for every submitted final source; feature removal is not proof of a slowdown.
- `provenance.json`: source hashes for the saved evidence used here.

One independent episode per task/model/condition. Policies differ in generation, feedback, and stopping. Related tasks are not independent production bugs. Usage is observed, not billed cost. No timed kernel-performance experiment is included. Model selection and Qwen withdrawal followed observation.

Token totals include provider-reported completion/reasoning usage where provided. Unknown usage remains separately counted;
neither unavailable prices nor interrupted requests are treated as zero cost. No new significance claims or hidden-driven patch selection are made.
