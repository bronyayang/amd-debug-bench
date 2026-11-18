# WaveFix information-ablation results

Completed **8/972 episodes**; 5 numerical passes. Updated 2026-11-18T19:02:57.158710+00:00.
Fully matched tasks across all 12 settings: 0/81. Interim results.

| Model | Condition | Passed/completed | Recoveries | Regressions | Proposals |
|---|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | no_report | 1/1 | 0 | 0 | 1 |
| Claude-Sonnet-5-5 | one_response | 1/1 | 0 | 0 | 1 |
| Claude-Sonnet-5-5 | self_review | 1/1 | 0 | 0 | 3 |
| Claude-Sonnet-5-5 | feedback | 1/1 | 0 | 0 | 1 |
| GPT-oss-20B | no_report | 0/1 | 0 | 0 | 1 |
| GPT-oss-20B | one_response | 0/1 | 0 | 0 | 1 |
| GPT-oss-20B | self_review | 0/1 | 0 | 0 | 3 |
| GPT-oss-20B | feedback | 1/1 | 1 | 0 | 2 |
| Qwen3.8-Flash-Next | no_report | 0/0 | 0 | 0 | 0 |
| Qwen3.8-Flash-Next | one_response | 0/0 | 0 | 0 | 0 |
| Qwen3.8-Flash-Next | self_review | 0/0 | 0 | 0 | 0 |
| Qwen3.8-Flash-Next | feedback | 0/0 | 0 | 0 | 0 |

Partial cells can cover different tasks; compare matched task IDs in `metrics.json` before drawing conclusions.
The full experiment uses the same 81 tasks and three repeats per input on MI250. Levels describe repair scope.
One independent episode per cell; aggregate differences do not establish stable probabilities or generalization to independent production bugs.
The self-review control has the same maximum proposal budget as feedback. Feedback also uses visible-pass early stopping.
Patch-removal and changed-line flags are lexical review aids. Passing finite tests does not prove race freedom, root-cause understanding, or speed. No performance threshold is imposed.

Observed tokens including unfinished episodes: 193,284 input, 70,527 output. Unknown-usage calls: 21. Dollar cost not inferred.
