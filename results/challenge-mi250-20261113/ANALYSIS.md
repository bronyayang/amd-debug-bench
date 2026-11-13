# MI250 operator challenge: results and analysis

Nine new validated tasks bring the repository to **81 tasks in two separate cohorts**: the original 72 and this nine-task challenge. The original tasks and their completed results are preserved. This extension uses complete attention, grouped GEMM, and normalization/quantization pipelines to make fault localization less explicit. It contains six L3 and three L2 tasks; these remain repair-scope labels. Across both cohorts the count is 48 L1, 15 L2, and 18 L3.

All **81 scheduled model episodes** completed. The following counts require a patch to pass all four visible and ten hidden configurations, each run three times on MI250. Passing also requires unchanged inputs, intact guards, and identical output hashes across repeats.

| Gateway deployment | One response | Three self-review proposals | Up to three proposals with execution feedback |
|---|---:|---:|---:|
| Claude-Sonnet-5-5 | 9/9 | 9/9 | 9/9 |
| gpt-5.3-codex | 8/9 | 8/9 | 8/9 |
| GPT-oss-120B | 7/9 | 5/9 | 6/9 |

The challenge produces substantive numerical failures and distinguishes these deployments, but it does not eliminate the ceiling for the strongest deployment in this run. More complete pipelines alone are not enough to make every task difficult. The observed results also do not support a universal improvement from execution feedback. Each cell has one independently generated episode per task, so differences between conditions are descriptive, not stable success probabilities or a causal estimate.

## What was compared

The source, packages, mathematical references, checker, prompts, model settings, and selection policies were frozen before any model calls. Implementation commit: `bba9c11f3c3a9c255407ab5a1fbb2dfc1aa790f1`; freeze record committed as `c19ba91`. The [frozen protocol](../../challenge/PLAN.md) and [hash manifest](../../challenge/frozen.json) remain unchanged. The challenge README is the original pre-evaluation snapshot.

- **One response:** one fresh request and one selected proposal. This is the comparison without an iterative repair loop; it still receives the initial failure report and is scored by the same evaluator.
- **Self-review:** three proposals with generic review requests and no compiler, test, or formatting feedback. Only proposal three is selected. Proposal one is scored after all model calls in that episode, so its outcome cannot influence revision.
- **Execution feedback:** at most three proposals with visible compiler/test or interface feedback. The first visible pass ends repair; otherwise proposal three is selected. Hidden outcomes are only used for final scoring.

All conditions receive the same faulty full source, operation contract, device information, and initial failure report. They have no browsing/search tools, AMD reference note, healthy source, mutation explanation, or hidden inputs. The three Gateway deployment labels are those in the saved catalog; this report does not independently verify the providers' underlying model weights. Each response has a 16,384-token cap, with provider defaults for sampling/reasoning. A deterministic shuffled schedule interleaves the conditions and deployments using three API workers and three GPU slots.

## First proposals, revisions, and failure types

| Condition | First-proposal passes | Final passes | Fail → pass | Pass → fail | Proposals |
|---|---:|---:|---:|---:|---:|
| one_response | 24/27 | 24/27 | 0 | 0 | 27 |
| self_review | 21/27 | 22/27 | 2 | 1 | 81 |
| feedback | 20/27 | 23/27 | 3 | 0 | 38 |

First proposals from the three conditions are distinct generations and have different continuation instructions. A difference between independent episodes is not a within-episode regression. In the feedback condition, a first proposal rejected by the interface or failing visible tests cannot count as an all-input pass; no extra hidden execution is needed for that classification.

- `self_review` recoveries by the first proposal's observed failure: numerical: 1, compilation: 1.
- `feedback` recoveries by the first proposal's observed failure: numerical: 2, interface: 1.

There were **11 final numerical failures and one final compilation failure**. One proposal was rejected by the interface. A header-allowlist rejection is an interface outcome; it is not evidence that the rejected source executed incorrectly. The sole terminal compilation failure used a 32-bit synchronized-shuffle mask where the pinned HIP headers require 64 bits. No recorded response was marked as truncated or token-limited.

Concrete examples from the saved traces:

- **Feedback recovered numerical errors:** GPT-oss ch006 first replaced MFMA with scalar GEMM but introduced incorrect group offsets. Visible mismatch reports were followed by corrected offsets and a final pass. Its ch005 feedback episode recovered using scalar GEMM with per-element partition masks, which permits unaligned splits.
- **Feedback did not always recover localization:** GPT-oss ch001 revised workspace pitches and empty-row handling while leaving the defective LDS readers unchanged; its final patch failed 12/14 configurations. GPT-oss ch007 changed accumulation precision but retained width-32 statistics shuffles and failed 8/14. Codex ch009 left the lane index unconverted to a byte address and failed 12/14.
- **Self-review both helped and harmed:** GPT-oss ch004 corrected its own group-prefix arithmetic and passed; ch005 replaced an unavailable BF16-conversion intrinsic and recovered from a compilation failure. Codex ch004's first patch passed all 14 configurations, but its third changed one A-group extent formula and failed eight. This is a measured within-episode regression, retained under the frozen selection rule.
- **Interface recovery differs from numerical recovery:** GPT-oss feedback ch009 initially included disallowed `<cfloat>` and was rejected before execution. Its second proposal used allowed headers and passed. The first proposal's numerical behavior was not measured.

See [trace review notes](review-notes.md), [every final patch diff](evaluation/patches/), and [per-episode metrics](evaluation/episodes.csv). Narratives and claimed root causes do not determine the numerical score.

## Task-level outcomes

Each row aggregates nine episodes: three conditions for each of three deployments. These are repeated attempts on a shared task, not nine independent bugs.

| Task | Pipeline | Final passes across all conditions/models |
|---|---|---:|
| ch001 | attention | 6/9 |
| ch002 | attention | 9/9 |
| ch003 | attention | 7/9 |
| ch004 | grouped GEMM | 8/9 |
| ch005 | grouped GEMM | 9/9 |
| ch006 | grouped GEMM | 7/9 |
| ch007 | normalization / quantization | 8/9 |
| ch008 | normalization / quantization | 9/9 |
| ch009 | normalization / quantization | 6/9 |

Repair-scope labels do not rank the measured difficulty: L2 tasks passed 20/27 episodes and L3 tasks passed 49/54. The smaller local fixes can still require precise AMD instruction semantics. These counts concern this small shared-pipeline cohort.

## What a passing repair means

The frozen contract permits alternative GPU algorithms and imposes no performance threshold. Several passing patches remove MFMA or replace `ds_bpermute` with shuffles. For example, Sonnet feedback ch001 replaces both matrix products with scalar GPU dot products and passes. This demonstrates correctness on the checked inputs, not recovery of the intended edit or preservation of matrix-instruction performance. No kernel speedup or acceptable production latency is established by this evaluation.

Among the 69 passing final submissions, 19 remove MFMA and seven remove `ds_bpermute`. These are counts of submitted patches, not independent tasks. [Static markers](evaluation/patch-review.json) flag instruction removal and selected suspicious host/file/process constructs for review. They do not change scores and are not a race detector. Targeted source reviews are documented separately. The duplicate-write concern in the earlier 72-task evaluation must not be attributed to this challenge without new evidence.

## Validation, usage, and reproducibility

The final nine definitions passed 1,134 construction-validation invocations: 378 healthy passes, 378 restored passes, 267 expected faulty numerical failures, and 111 passing fault configurations. All observed input/output/workspace guard checks passed. The first version of ch002 required a construction correction before model calls; its 126 earlier invocations are preserved, bringing development validation to 1,260 invocations. The [construction review](construction-review.md) records the correction and reference design.

The local suite passed **82 tests**. The final artifact audit checked **81 episodes**, **146 proposals**, **146 API journals**, **145 matching local/remote GPU reports**, and **4,854 model-evaluation operator invocations**. It verifies saved score aggregation, exact prompts, the feedback boundary, source/package hashes, the complete schedule, and the final seal. It makes no model or GPU calls and does not rerun the kernels.

API errors: 0; GPU transport errors: 0; unknown-usage calls: 0. Recorded guard-failure trials: 0; configurations with unstable repeated output hashes: 7 (all also failed numerical checks); numerically passing configurations rejected solely for unstable repeated output hashes: 0. No completed episode was resampled.

| Condition | Proposals | Reported input tokens | Reported output tokens |
|---|---:|---:|---:|
| one_response | 27 | 389,798 | 86,055 |
| self_review | 81 | 1,339,055 | 236,034 |
| feedback | 38 | 582,797 | 128,519 |

Total reported usage: **2,311,650 input and 450,608 output tokens**. Provider usage records are preserved, including available reasoning/cache fields. Dollar cost is unknown because Gateway prices were not verified. Early stopping changes actual usage, so equal per-response caps do not imply equal compute budgets.

Execution used MI250/gfx90a with Torch `2.9.1+rocm7.2.0.git7e1940d4`, HIP `7.2.26015-fc0010cf6a`, and the [pinned container image](container.json). Preflight verified 384 backend header hashes and [67 staged worker source hashes](frozen-worker-verification.json). The container has network disabled; API credentials remain local.

Raw model conversations, request journals, proposals, scores, schedule, and seal are in `model-evidence.tar.gz`. `evidence-final.tar.gz` contains GPU-side sources, compiler/process diagnostics, and reports, excluding compiled shared libraries. Earlier construction archives remain available. `artifact-checks.json` records archive/credential checks; `artifacts.json` records final file hashes. Cleanup is recorded in `cleanup.txt` and `cleanup-verification.json`; the remote workspace and evidence are preserved.

Regenerate reports after extracting the raw model archive into the repository and the GPU archive into the ignored collection directory:

```bash
python3 report_challenge.py
python3 audit_challenge.py --remote-root results/challenge-mi250-20261113/collected
```

## Scope and next step

These are nine authored fault-injection tasks sharing three pipelines, with implementation/mechanism connections to AMD bug-fix research. They are not nine independent production reproductions. Only MI250 was evaluated for this cohort. FP16/BF16 storage, AMD matrix instructions, wave64 reductions, LDS layouts, and byte-addressed lane permutations make the implementation relevant to AMD; some underlying layout/partition errors are general GPU-programming mistakes. The experiment does not establish cross-generation AMD robustness, unseen-family generalization, race freedom, or production repair performance.

The useful course-project result is a reproducible benchmark and comparison that exposes incorrect localization, alternative-algorithm repairs, and both recovery and regression during revision. Preserve this cohort and its results. If a further experiment is needed, the most informative extension is a separately declared performance-preserving repair condition or repeated generations on the same frozen tasks, rather than editing tasks after seeing failures. Any speed threshold or new selection rule needs a new protocol and new results.
