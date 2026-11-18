# What the experiment measures

The new comparison keeps WaveFix at 81 tasks and varies the model and available
debugging information. `no_report` versus `one_response` measures the effect of
the initial visible failure report under a one-proposal policy. `self_review`
versus `feedback` compares two three-proposal budgets, with feedback stopping on
visible success. Their first proposals are independent, so this is a comparison
of complete policies rather than branching identical starting patches.

The operation contract, faulty source, device information, and task constraints
remain supplied. Removing the mathematical contract would make the repair
problem less specified, complicating interpretation of a failure. A structured
information ablation is more useful here than changing arbitrary prompt wording
along with the information.

## New results: limited to the first attention task so far

Eight episodes completed before the Qwen transport recovery. On ch001:

| Model | No initial report | Report, one proposal | Three self-reviews | Execution feedback |
|---|---|---|---|---|
| Claude-Sonnet-5-5 | Pass | Pass | Pass | Pass |
| GPT-oss-20B | Numerical failure | Numerical failure | Compilation failure | Pass on proposal 2 |

This is **one task**, not an estimate of performance on the full benchmark.
Qwen repair outcomes were not available at this checkpoint. The live
`evaluation/README.md` and `evaluation/metrics.json` supersede these progress
counts as the frozen 972-episode schedule advances.

The traces already illustrate why pass rate needs accompanying analysis:

- Sonnet repairs consistency by changing LDS writers instead of restoring the
  injected reader edits. It retains MFMA and passes. Exact reference-patch
  matching would reject this valid alternative.
- GPT-oss-20B without the report changes an already conservative workspace
  allocation and misses the LDS bug. With the report, its independent one-shot
  rewrite introduces softmax defects. Both final patches fail numerically.
- GPT-oss-20B feedback recovers from invalid C++ pointer casts and passes after
  replacing MFMA with scalar GPU computation. This is compiler-error recovery;
  it is not evidence that numerical feedback taught the original root cause.
- Its self-review policy introduces a 32-bit synchronized-shuffle mask rejected
  by AMD's 64-bit-mask header requirement.

See `review-notes.md` for code evidence and the separate static memory-access
concern in a numerically passing patch. No kernel latency has been measured.

## Additional numbers from the earlier saved patches

The analysis of all 513 earlier final sources makes no new model calls and
keeps their different protocols separate. It verifies the package hashes
against those experiments' manifests before inspecting the patches.

In the earlier nine-task pipeline experiment, there are 69 passing final
submissions across three deployments and three policies:

- Of the **46 passing submissions** whose original source contains MFMA,
  **19 remove its source instruction markers**.
- Of the **23 passing submissions** whose original source contains
  `ds_bpermute`, **seven remove its source instruction markers**.

These are submission counts, not counts of independent bugs. The feature
detector strips comments and recognizes builtin and inline-assembly markers;
it does not inspect compiled ISA. Removing an operation can be a legitimate
repair. These counts motivate inspecting repair strategy and eventually
measuring performance; they do not establish a slowdown.

The full per-model/per-policy table and patch metrics are in
`historical-patch-analysis/README.md`, `metrics.json`, and `patches.csv`.
