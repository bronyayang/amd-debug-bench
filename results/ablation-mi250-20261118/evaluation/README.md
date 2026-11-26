# WaveFix information-ablation results

Completed **735/972 episodes**; 593 numerical passes. Updated 2026-11-26T22:14:13.959904+00:00.
Fully matched tasks across all 12 settings: 21/81. Interim results.

| Model | Condition | Passed/completed | Recoveries | Regressions | Proposals |
|---|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | no_report | 81/81 | 0 | 0 | 81 |
| Claude-Sonnet-5-5 | one_response | 80/81 | 0 | 0 | 81 |
| Claude-Sonnet-5-5 | self_review | 81/81 | 0 | 0 | 243 |
| Claude-Sonnet-5-5 | feedback | 81/81 | 2 | 0 | 83 |
| GPT-oss-20B | no_report | 59/81 | 0 | 0 | 81 |
| GPT-oss-20B | one_response | 65/81 | 0 | 0 | 81 |
| GPT-oss-20B | self_review | 66/81 | 10 | 0 | 243 |
| GPT-oss-20B | feedback | 74/81 | 17 | 0 | 116 |
| Qwen3.8-Flash-Next | no_report | 0/22 | 0 | 0 | 22 |
| Qwen3.8-Flash-Next | one_response | 0/22 | 0 | 0 | 22 |
| Qwen3.8-Flash-Next | self_review | 3/21 | 3 | 0 | 63 |
| Qwen3.8-Flash-Next | feedback | 3/22 | 1 | 0 | 62 |

Submission failures and the starting failure of successful recoveries are recorded separately in `metrics.json`.
An empty length-limited response is a missing submission under the output budget, not an executed numerical failure.
Recovery from an invalid first submission does not establish correction of an executed kernel bug.

| Model | Completed proposals | Empty length-limited proposals | Final submission issues |
|---|---:|---:|---:|
| Claude-Sonnet-5-5 | 488 | 0 | 0 |
| GPT-oss-20B | 521 | 0 | 7 |
| Qwen3.8-Flash-Next | 169 | 156 | 80 |

Partial cells can cover different tasks; compare matched task IDs in `metrics.json` before drawing conclusions.
The full experiment uses the same 81 tasks and three repeats per input on MI250. Levels describe repair scope.
One independent episode per cell; aggregate differences do not establish stable probabilities or generalization to independent production bugs.
The self-review control has the same maximum proposal budget as feedback. Feedback also uses visible-pass early stopping.
Patch-removal and changed-line flags are lexical review aids. Passing finite tests does not prove race freedom, root-cause understanding, or speed. No performance threshold is imposed.

Observed tokens including unfinished episodes: 11,776,092 input, 4,559,514 output. Unknown-usage calls: 67. Dollar cost not inferred.
