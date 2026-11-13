# Frozen MI250 evaluation

Benchmark commit: `a5fdf008bb976378502877021a95bbb0479b1d74`.

Recorded 432 of 432 scheduled episodes. Completed 432; successful 432.

| Model | Condition | Level | Completed | First attempt | Final success | Visible pass / hidden fail |
|---|---|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | baseline | L1 | 48 | 47 | 48 | 0 |
| Claude-Sonnet-5-5 | baseline | L2 | 12 | 12 | 12 | 0 |
| Claude-Sonnet-5-5 | baseline | L3 | 12 | 12 | 12 | 0 |
| Claude-Sonnet-5-5 | reference | L1 | 48 | 48 | 48 | 0 |
| Claude-Sonnet-5-5 | reference | L2 | 12 | 12 | 12 | 0 |
| Claude-Sonnet-5-5 | reference | L3 | 12 | 12 | 12 | 0 |
| GPT-oss-120B | baseline | L1 | 48 | 38 | 48 | 0 |
| GPT-oss-120B | baseline | L2 | 12 | 11 | 12 | 0 |
| GPT-oss-120B | baseline | L3 | 12 | 10 | 12 | 0 |
| GPT-oss-120B | reference | L1 | 48 | 37 | 48 | 0 |
| GPT-oss-120B | reference | L2 | 12 | 7 | 12 | 0 |
| GPT-oss-120B | reference | L3 | 12 | 9 | 12 | 0 |
| gpt-5.3-codex | baseline | L1 | 48 | 46 | 48 | 0 |
| gpt-5.3-codex | baseline | L2 | 12 | 12 | 12 | 0 |
| gpt-5.3-codex | baseline | L3 | 12 | 11 | 12 | 0 |
| gpt-5.3-codex | reference | L1 | 48 | 47 | 48 | 0 |
| gpt-5.3-codex | reference | L2 | 12 | 12 | 12 | 0 |
| gpt-5.3-codex | reference | L3 | 12 | 10 | 12 | 0 |

**These are numerical test passes.** Manual review found concerns in some passing patches; see `manual-review-flags.json`. Those findings remain separate from the original frozen scores.

## Interpretation

One independent episode per model, task and condition, up to three patches, 16,384 output tokens per response. The first visible-passing patch ends repair; only then is it scored on hidden inputs. First-attempt success means that first patch passes final scoring. Temperature and reasoning effort use provider defaults.

Levels describe repair scope, not empirical difficulty. These are authored fault injections; task variants share mechanisms and are not independent production bugs. Hidden tests are finite evidence, not a proof of correctness. There is no performance threshold, and alternative GPU algorithms are allowed.

The reference condition runs after baseline. Paired changes from one sample are descriptive and may reflect sampling or Gateway changes as well as the note. The existing note mainly covers low-level AMD semantics; it does not specifically teach every operator mechanism.

Token counts are observed API usage. Dollar costs are unknown because Gateway deployment pricing was not verified. Retried transport errors remain in the call records and may have unknown billed usage. API and evaluator errors are excluded from repair-success denominators.

Patch diffs and automated review flags are in `patch-review.csv` and `patches/`. Automated flags are review aids, not additional scoring rules. The hand-reviewed interpretation is recorded separately in `ANALYSIS.md`.
