# Challenge comparison results

Recorded 81/81 completed episodes. Source freeze: `bba9c11f3c3a9c255407ab5a1fbb2dfc1aa790f1`.

| Model | Condition | Final test passes | First-response passes | Regressions | Proposals |
|---|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | feedback | 9/9 | 9/9 | 0 | 9 |
| Claude-Sonnet-5-5 | one_response | 9/9 | 9/9 | 0 | 9 |
| Claude-Sonnet-5-5 | self_review | 9/9 | 9/9 | 0 | 27 |
| GPT-oss-120B | feedback | 6/9 | 3/9 | 0 | 18 |
| GPT-oss-120B | one_response | 7/9 | 7/9 | 0 | 9 |
| GPT-oss-120B | self_review | 5/9 | 3/9 | 0 | 27 |
| gpt-5.3-codex | feedback | 8/9 | 8/9 | 0 | 11 |
| gpt-5.3-codex | one_response | 8/9 | 8/9 | 0 | 9 |
| gpt-5.3-codex | self_review | 8/9 | 9/9 | 1 | 27 |

One-response runs are independent standalone requests. Self-review always selects the third submission, with no intervening execution or formatting feedback. Its first submission is scored only after all model calls finish. Feedback runs stop at the first visible pass or three proposals. Hidden outcomes never become model feedback.

All conditions share the task packages and initial failure report. They have no browsing or AMD reference note. Self-review and feedback have the same maximum response budget, but feedback can stop early. Actual token use is reported separately.

A pass requires numerical tolerances, unchanged inputs, intact guards, and identical output hashes across three trials on all 14 configurations. These finite checks do not prove race freedom. No performance threshold is imposed. Feature-removal markers are review aids, not scoring violations.

Nine tasks share three pipelines. One episode per task/model/condition provides a descriptive comparison; it does not establish stable success rates or generalization to independent production bug families.

Observed input/output tokens: 2,311,650 / 450,608. Actual dollar cost is unknown.
