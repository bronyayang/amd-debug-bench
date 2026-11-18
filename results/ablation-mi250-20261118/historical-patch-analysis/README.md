# Historical patch analysis

This analysis reuses saved repairs. It makes no model/GPU calls and does not combine the different historical protocols into one accuracy estimate.

| Experiment | Model | Condition | Passing sources | Same tokens as healthy source | Remove an original GPU feature |
|---|---|---|---:|---:|---:|
| original_72 | Claude-Sonnet-5-5 | baseline | 72 | 1 | 9 |
| original_72 | Claude-Sonnet-5-5 | reference | 72 | 1 | 5 |
| original_72 | GPT-oss-120B | baseline | 72 | 1 | 14 |
| original_72 | GPT-oss-120B | reference | 72 | 1 | 14 |
| original_72 | gpt-5.3-codex | baseline | 72 | 0 | 11 |
| original_72 | gpt-5.3-codex | reference | 72 | 2 | 11 |
| pipelines_9 | Claude-Sonnet-5-5 | feedback | 9 | 2 | 2 |
| pipelines_9 | Claude-Sonnet-5-5 | one_response | 9 | 0 | 2 |
| pipelines_9 | Claude-Sonnet-5-5 | self_review | 9 | 1 | 3 |
| pipelines_9 | GPT-oss-120B | feedback | 6 | 0 | 3 |
| pipelines_9 | GPT-oss-120B | one_response | 7 | 0 | 2 |
| pipelines_9 | GPT-oss-120B | self_review | 5 | 0 | 1 |
| pipelines_9 | gpt-5.3-codex | feedback | 8 | 1 | 3 |
| pipelines_9 | gpt-5.3-codex | one_response | 8 | 1 | 5 |
| pipelines_9 | gpt-5.3-codex | self_review | 8 | 0 | 5 |

Feature disappearance is detected after stripping comments while preserving inline-assembly strings. It indicates a source change worth reviewing, not a speed regression or violation of the score.
A correct alternative algorithm need not match the healthy implementation. Conversely, numerical success does not establish race freedom or absence of invalid memory accesses.
Models can remove an intrinsic while leaving an equivalent implementation elsewhere; compiled instruction behavior requires separate measurement. See the prior experiment analyses for manual findings.
