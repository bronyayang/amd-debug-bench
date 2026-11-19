# WaveFix information-ablation results

Completed **129/972 episodes**; 68 numerical passes. Updated 2026-11-19T19:27:54.437782+00:00.
Fully matched tasks across all 12 settings: 10/81. Interim results.

| Model | Condition | Passed/completed | Recoveries | Regressions | Proposals |
|---|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | no_report | 11/11 | 0 | 0 | 11 |
| Claude-Sonnet-5-5 | one_response | 11/11 | 0 | 0 | 11 |
| Claude-Sonnet-5-5 | self_review | 10/10 | 0 | 0 | 30 |
| Claude-Sonnet-5-5 | feedback | 11/11 | 0 | 0 | 11 |
| GPT-oss-20B | no_report | 3/11 | 0 | 0 | 11 |
| GPT-oss-20B | one_response | 5/10 | 0 | 0 | 10 |
| GPT-oss-20B | self_review | 7/11 | 2 | 0 | 33 |
| GPT-oss-20B | feedback | 7/11 | 2 | 0 | 21 |
| Qwen3.8-Flash-Next | no_report | 0/10 | 0 | 0 | 10 |
| Qwen3.8-Flash-Next | one_response | 0/11 | 0 | 0 | 11 |
| Qwen3.8-Flash-Next | self_review | 2/11 | 2 | 0 | 33 |
| Qwen3.8-Flash-Next | feedback | 1/11 | 0 | 0 | 31 |

Submission failures and the starting failure of successful recoveries are recorded separately in `metrics.json`.
An empty length-limited response is a missing submission under the output budget, not an executed numerical failure.
Recovery from an invalid first submission does not establish correction of an executed kernel bug.

| Model | Completed proposals | Empty length-limited proposals | Final submission issues |
|---|---:|---:|---:|
| Claude-Sonnet-5-5 | 63 | 0 | 0 |
| GPT-oss-20B | 75 | 0 | 2 |
| Qwen3.8-Flash-Next | 85 | 77 | 40 |

Partial cells can cover different tasks; compare matched task IDs in `metrics.json` before drawing conclusions.
The full experiment uses the same 81 tasks and three repeats per input on MI250. Levels describe repair scope.
One independent episode per cell; aggregate differences do not establish stable probabilities or generalization to independent production bugs.
The self-review control has the same maximum proposal budget as feedback. Feedback also uses visible-pass early stopping.
Patch-removal and changed-line flags are lexical review aids. Passing finite tests does not prove race freedom, root-cause understanding, or speed. No performance threshold is imposed.

Observed tokens including unfinished episodes: 3,178,857 input, 1,871,453 output. Unknown-usage calls: 45. Dollar cost not inferred.
