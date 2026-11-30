# Completed MI250 lenient-extraction rescore

The [report](REPORT.md) analyzes saved submissions rejected by the original
single-block extractor. The extraction rules and scoring protocol were frozen
before GPU execution in commit `138a30dd672f4251f153e02c3126c1875e8c2f8e`;
see [the protocol](../../lenient_rescore/RULES.md) and
[extraction implementation](../../lenient_rescore/rules.py).
No model was called and no extracted source was repaired or completed.

Three original successful-source controls, 189 selected-source evaluations,
and 202 earlier-proposal evaluations completed on MI250 (`gfx90a`). All
visible and heldout configurations used the original scoring path and three
trials. The selected sources cover 167 rejected episodes; extra sources are
predeclared candidate-choice sensitivity checks.

| Rejected selected responses | No report recovered | One response recovered | Self-review recovered | Feedback last proposal passed |
| --- | ---: | ---: | ---: | ---: |
| Set A: multiple blocks (131 episodes) | 29 | 40 | 19 | 1 |
| Set B: no complete recognized block (36 episodes) | 0 | 0 | 0 | 0 |

Adjusted pooled selected-repair success is identical for Set A alone and
Sets A and B together:

| Policy | Original | With lenient extraction |
| --- | ---: | ---: |
| No report | 427/567 (75.3%) | 456/567 (80.4%) |
| One response | 442/567 (78.0%) | 482/567 (85.0%) |
| Self-review | 486/567 (85.7%) | 505/567 (89.1%) |

Feedback remains 536/567 (94.5%). Its one recovered last proposal is not a
counterfactual: a different parser could have changed earlier feedback and
later proposals. Feedback's descriptive advantage over self-review therefore
shrinks from 8.8 to 5.5 percentage points. Original evaluation scores remain
unchanged; these adjusted rates are a separate analysis.

Published evidence includes:

- [Selected sources and outcomes](episodes.csv),
  [earlier-proposal outcomes](nonselected_episodes.csv), and all summary CSVs.
- [Candidate checks](candidate_checks.csv), [extraction records](extractions.json),
  [Set B classification](set_b_classification.csv), and exact extracted
  [sources](sources/), including sensitivity candidates.
- [GPU scoring evidence](collected/rescore-input/scored/): per-source reports,
  process records, and compiler diagnostics for all three controls and 391
  candidate evaluations. Compiled binaries and duplicate compiler input copies
  are omitted; the extracted source files are retained.
- [Pre-GPU audit](pre_gpu_audit.json), [frozen hashes](freeze.json),
  [input provenance](input_provenance.json), [environment](environment.json),
  [post-run integrity check](post-run-remote-integrity.json), and
  [completion receipt](completion.json).
- [Artifact manifest](artifact_manifest.csv), listing byte counts and SHA-256
  hashes of every published file in this directory except the manifest itself.

The original analysis script, [analyze.py](analyze.py), is preserved as executed.
It requires the original local checkout and private `runs/` evidence to verify
the full input provenance. Raw provider response/request files remain local;
the public extraction records retain candidate text and selection details.
The report and audit files preserve their completion-time bytes and hashes.
Statements there that results were uncommitted and unpushed describe the state
at collection; the user subsequently authorized publication on November 30.

Local operational records remain available in the evaluation workspace but
are excluded from Git: shared-node occupancy and cleanup inventories,
container setup diagnostics, the initial failed infrastructure attempt,
orchestration scripts/logs, and staging/collection archives. References to
these paths in the historical report and receipts identify local evidence.
The failed control was retained locally and all three controls passed in a
fresh workspace before candidate scoring. All owned scoring containers were
released. The paper was not edited by this rescore or its publication.
