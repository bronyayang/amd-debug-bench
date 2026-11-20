# WaveFix information-ablation results

Completed **511/972 episodes**; 415 numerical passes. Updated 2026-11-20T22:59:40.581811+00:00.
Fully matched tasks across all 12 settings: 13/81. Interim results.

| Model | Condition | Passed/completed | Recoveries | Regressions | Proposals |
|---|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | no_report | 81/81 | 0 | 0 | 81 |
| Claude-Sonnet-5-5 | one_response | 80/81 | 0 | 0 | 81 |
| Claude-Sonnet-5-5 | self_review | 81/81 | 0 | 0 | 243 |
| Claude-Sonnet-5-5 | feedback | 81/81 | 2 | 0 | 83 |
| GPT-oss-20B | no_report | 17/33 | 0 | 0 | 33 |
| GPT-oss-20B | one_response | 22/33 | 0 | 0 | 33 |
| GPT-oss-20B | self_review | 23/33 | 9 | 0 | 99 |
| GPT-oss-20B | feedback | 27/34 | 7 | 0 | 57 |
| Qwen3.8-Flash-Next | no_report | 0/14 | 0 | 0 | 14 |
| Qwen3.8-Flash-Next | one_response | 0/14 | 0 | 0 | 14 |
| Qwen3.8-Flash-Next | self_review | 2/13 | 2 | 0 | 39 |
| Qwen3.8-Flash-Next | feedback | 1/13 | 0 | 0 | 37 |

Submission failures and the starting failure of successful recoveries are recorded separately in `metrics.json`.
An empty length-limited response is a missing submission under the output budget, not an executed numerical failure.
Recovery from an invalid first submission does not establish correction of an executed kernel bug.

| Model | Completed proposals | Empty length-limited proposals | Final submission issues |
|---|---:|---:|---:|
| Claude-Sonnet-5-5 | 488 | 0 | 0 |
| GPT-oss-20B | 222 | 0 | 4 |
| Qwen3.8-Flash-Next | 104 | 96 | 51 |

Partial cells can cover different tasks; compare matched task IDs in `metrics.json` before drawing conclusions.
The full experiment uses the same 81 tasks and three repeats per input on MI250. Levels describe repair scope.
One independent episode per cell; aggregate differences do not establish stable probabilities or generalization to independent production bugs.
The self-review control has the same maximum proposal budget as feedback. Feedback also uses visible-pass early stopping.
Patch-removal and changed-line flags are lexical review aids. Passing finite tests does not prove race freedom, root-cause understanding, or speed. No performance threshold is imposed.

Observed tokens including unfinished episodes: 8,793,550 input, 3,217,500 output. Unknown-usage calls: 60. Dollar cost not inferred.
