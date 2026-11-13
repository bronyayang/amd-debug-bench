# Evaluation findings

All three Gateway deployments completed all 72 tasks in both conditions on MI250. Every final patch passed the frozen numerical checker. This is a ceiling result for final success under the three-patch budget, not evidence that every submitted patch is a sound production repair. A static review found concurrent duplicate writes in one passing patch.

The corpus remains 48 L1, 12 L2 and 12 L3 tasks. Levels describe the scope of the intended repair; they are not changed by these scores. The sources, packages, evaluator and AMD note are pinned to `a5fdf008bb976378502877021a95bbb0479b1d74`.

## First response and final scoring

| Gateway deployment | Baseline first response | With AMD note, first response | Baseline final | With AMD note, final |
|---|---:|---:|---:|---:|
| Claude-Sonnet-5-5 | 71/72 | 72/72 | 72/72 | 72/72 |
| gpt-5.3-codex | 69/72 | 69/72 | 72/72 | 72/72 |
| GPT-oss-120B | 59/72 | 53/72 | 72/72 | 72/72 |

First-response success requires the first proposed file to pass final scoring. The harness stops at the first visible pass or three proposed files, then scores the last valid file on visible and hidden inputs. These are adaptive repairs, not three independent samples. Hidden outcomes never become model feedback.

All 48 L1, 12 L2 and 12 L3 tasks passed final scoring for every deployment in both conditions. The complete first-response breakdown by level is in `README.md` and `metrics.json`. No visible-passing patch subsequently failed hidden inputs in this run. That observation does not prove general correctness or rule out checker blind spots.

## What the extra attempts mean

Across 432 episodes, the harness recorded 473 proposal attempts. The unsuccessful attempt statuses were {"executed": 14, "invalid_patch": 23, "process_failed": 4}. These counts describe attempts, not distinct tasks. All four process failures were compilation errors. `invalid_patch` is an interface rejection, `process_failed` includes compilation, and `executed` here means the proposed file ran but failed visible checks.

The baseline had 17 extra responses: ten formatting rejections, six numerical failures and one compilation failure. GPT-oss accounted for nine of those formatting rejections. Thus its first-response gap should not be described entirely as a gap in kernel reasoning.

Examples from the saved traces:
- **AMD offset units:** on amd021, both Codex and GPT-oss initially misinterpreted auxiliary element indices as byte offsets. Feedback led both to multiply by `sizeof(int32_t)` before the raw-buffer load.
- **Lane permutation:** on amd019, GPT-oss removed a five-bit lane truncation but still passed a lane index directly to `ds_bpermute`, whose argument is a byte address. Its next patch used a global gather.
- **Coupled attention stages:** on amd071, Codex initialized empty partitions to output zero and LSE negative infinity, but merge still computed an indeterminate infinity subtraction. Its second patch explicitly skipped empty records. This is a substantive repair across producer and consumer stages.
- **Compiler feedback:** on amd054, GPT-oss first called an unavailable hipCUB overload, then corrected it from the compiler output.
- **Formatting:** on amd056, GPT-oss supplied a short explanatory code block plus the complete corrected file. The frozen parser requires exactly one block, so this consumed another response.

The model explanations are not scored. For example, an initially incorrect narrative diagnosis on amd021 eventually leads to a passing patch. Repair success is not a measurement of root-cause explanation accuracy.

## The AMD reference note

All final outcomes are unchanged because both conditions reach 100% numerical success. On operators, the baseline had 68/72 first-response passes and the note condition had 62/72. The note was written for shared AMD execution semantics and is not a guide to every operator pipeline.

| Deployment | First-response wins only with note | First-response wins only without note |
|---|---:|---:|
| gpt-5.3-codex | 1 | 1 |
| Claude-Sonnet-5-5 | 1 | 0 |
| GPT-oss-120B | 9 | 15 |

This is one independent episode per task and condition. Baseline ran before the note condition and straddled an outage; provider sampling and deployment variation are not controlled away. The paired differences are descriptive and do not establish a causal benefit or harm from the note. Related task variants are also not independent production bug families.

## A numerical pass can hide a problematic implementation

GPT-oss’s baseline amd059 patch replaces the BF16 MFMA pipeline with a scalar GPU GEMM. More seriously, it launches 64 threads per block but never uses a lane/thread index to assign output ownership: all 64 execute the same output loops and issue non-atomic writes to the same elements. It passes every numerical input. The output/guard checker does not establish race freedom.

The original numerical pass is preserved, with the source hash and static finding in `manual-review-flags.json`. This is not a post-hoc redefinition of the score. Nor should the remaining patches be called formally verified: manual review covered representative mechanisms and flagged sources, alongside automated scans of all final patches.

The same deployment’s reference-condition amd059 patch keeps MFMA and assigns outputs by lane. That contrast illustrates output variability; one sample does not show that the note caused the improvement.

Other passing repairs replace DPP with shuffles, buffer loads with global loads, or byte permutation with masks and shifts. Those alternatives are explicitly allowed. There is no performance threshold, and throughput was not measured. Removing an intrinsic alone is not a contract violation. Full diffs, feature-removal markers and review notes are retained.

## Usage and infrastructure history

| Deployment | Condition | Proposal attempts | Observed input tokens | Observed output tokens |
|---|---|---:|---:|---:|
| Claude-Sonnet-5-5 | baseline | 73 | 768,263 | 77,077 |
| Claude-Sonnet-5-5 | reference | 72 | 837,892 | 66,121 |
| gpt-5.3-codex | baseline | 75 | 661,033 | 34,959 |
| gpt-5.3-codex | reference | 76 | 720,830 | 35,426 |
| GPT-oss-120B | baseline | 85 | 761,121 | 138,291 |
| GPT-oss-120B | reference | 92 | 892,072 | 131,026 |

Observed repair-call usage totals 4,641,211 input and 482,900 output tokens. Dollar cost is unknown: actual Gateway deployment prices were not verified. Reported usage includes provider-reported reasoning tokens where exposed; aliases do not establish official public pricing.

An outage after 96 completed episodes left 14 API-error episodes, five evaluator-error episodes and six incomplete directories. Recovery archived these states, reused all saved responses and completed GPU reports, and resumed pending work without resetting the three-patch budget. Completed successes and failures were never resampled. All original outage records remain in the evidence.

There are 54 recorded API error calls and 6 interrupted requests with unknown usage. They are not zero-cost calls and are not scored as failed kernel repairs. Observed token totals therefore do not represent a complete billing total. Six small API-only readiness calls are recorded separately. Timing fields are retained for audit, but this interrupted run is not a controlled latency comparison.

## What this supports

The project now has a reproducible fault-injection corpus, bounded debugging harness, complete three-deployment evaluation, and concrete analysis of AMD unit mistakes, multi-stage repairs, response formatting and checker limitations. It does not yet demonstrate a difficult final-success benchmark for these deployments under three attempts.

For the course report, first-response results and trace-level failure analysis carry more information than the saturated final score. A future harder version should be frozen and evaluated separately, with explicit decisions about preservation of GPU algorithms, performance and race checking. Do not relabel the current levels or change these scores after seeing the results.

## Reproduction and evidence

The final artifact audit reproduced all 432 scores and checked 473 proposal attempts, 533 repair API call records, and 6,504 recorded GPU test invocations. The test-invocation count excludes readiness probes and is not a wall-clock performance measurement.

- `PLAN.md`, `manifest.json`: frozen definitions, package hashes, budgets and phase order.
- `episodes.csv`, `metrics.json`: one final record per model/task/condition, including first-response and per-level statistics.
- `artifact-audit.json`: score recomputation and prompt/source provenance checks.
- `model-evidence.tar.gz`: complete conversations, patches, visible/final reports, API logs and recovery history. Extract from the repository root to restore `runs/evaluation-mi250-20261112`.
- `gpu-evidence.tar.gz`: remote worker evidence, excluding compiled shared libraries.
- `worker-source.tar.gz`, `worker-source.json`, `environment.json`: pinned worker source and hardware/software checks.
- `recovery-adapter-used-20261113.py`, `recovery-ledger-20261113.json`: exact adapter used by the resumed experiment and its provenance. A later bookkeeping fix in the repository does not alter the run.
- `artifacts.json`: final archive and report checksums.
- `evidence-verification.json`: archive payload verification and an exact comparison of the model archive with the saved run.
- `cleanup.json`: removal of the evaluation container, preservation of the unrelated containers and remote workspace, and matching local/remote GPU archive hashes.

```bash
tar -xzf results/evaluation-mi250-20261112/model-evidence.tar.gz
python3 report_evaluation.py --run runs/evaluation-mi250-20261112 --output results/evaluation-mi250-20261112
python3 audit_evaluation.py --run runs/evaluation-mi250-20261112 --output results/evaluation-mi250-20261112/artifact-audit.json
```
