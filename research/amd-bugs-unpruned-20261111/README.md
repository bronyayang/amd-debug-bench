# Unpruned AMD kernel bug research

This is a benchmark-development research archive. It retains **14,856 bug-related search records from 11 repositories**: 12,677 PRs and 2,179 issues. Nothing was pruned based on benchmark suitability. It is not a claim of 14,856 AMD-specific bugs or runnable tasks.

All 103 date-partitioned search leaves completed with their expected unique result counts. Descriptions and metadata were collected for all records. All issue-comment and PR-review-summary connections are fully paginated at their captured versions: 30,647 comments and 35,057 review summaries. Inline review comments are a separate REST collection and remain incomplete.

**Technical reading is tracked separately:** [50 scoped source assessments](review-ledger.json), including 44 records beyond the earlier 64-record review and six revisited records. Some assessments cover a complete fix; others explicitly cover only a report or selected hunks. Read [the technical notes](DEEP_REVIEW.md) and [the mechanism-to-task map](DESIGN_MAP.md) for findings, triggering conditions, evaluation pitfalls, hardware requirements and unresolved questions. The combined historical/current reading covers 108 distinct source records at varying depth.

**The executable benchmark remains 48 validated tasks.** This pass adds research, source evidence, collection tools and independent CPU reasoning checks. It performs no GPU validation or model repair run. The earlier 31-candidate shortlist remains historical; the new archive does not discard records outside it.

## Patch collection status

2,769 PR diff responses are saved; five have changed-file counts that differ from captured metadata and need revision reconciliation. Another 26 PRs have paginated file-patch fallbacks (which may omit binary or oversized text patches), and five have an unavailable-diff record. The remaining 9,877 PR diff slots were not collected in the main archive. Some selected fixes are additionally preserved in the follow-up archive.

GitHub REST quota reached 0/5,000 during this pass. The downloader was stopped with its cache intact; it is not running in the background. Search, all record metadata, and all GraphQL discussion connections completed. REST patch/inline-comment work remains resumable. The recorded reset was 2026-11-12 18:58:17 UTC; check the current quota before resuming. A missing patch is not evidence against the reported bug.

## Repository coverage

| Repository | Records | PRs | Issues | Diff responses | File-patch fallbacks |
|---|---:|---:|---:|---:|---:|
| [ROCm/MIOpen](ROCm--MIOpen.md) | 979 | 692 | 287 | 0 | 0 |
| [ROCm/aiter](ROCm--aiter.md) | 1,612 | 1,428 | 184 | 1,411 | 13 |
| [ROCm/composable_kernel](ROCm--composable_kernel.md) | 690 | 635 | 55 | 630 | 5 |
| [ROCm/hipBLASLt](ROCm--hipBLASLt.md) | 368 | 365 | 3 | 0 | 0 |
| [ROCm/hipCUB](ROCm--hipCUB.md) | 48 | 48 | 0 | 0 | 0 |
| [ROCm/rocBLAS](ROCm--rocBLAS.md) | 282 | 235 | 47 | 0 | 0 |
| [ROCm/rocPRIM](ROCm--rocPRIM.md) | 117 | 107 | 10 | 107 | 0 |
| [ROCm/rocThrust](ROCm--rocThrust.md) | 51 | 49 | 2 | 0 | 0 |
| [ROCm/rocWMMA](ROCm--rocWMMA.md) | 57 | 57 | 0 | 57 | 0 |
| [ROCm/rocm-libraries](ROCm--rocm-libraries.md) | 3,602 | 3,354 | 248 | 560 | 8 |
| [triton-lang/triton](triton-lang--triton.md) | 7,050 | 5,707 | 1,343 | 4 | 0 |

## Search scope and limits

Creation cutoff: **2026-11-11**, with no open/closed/merged-state filter. Search terms are `fix`, `bug`, `incorrect`, `wrong`, `crash`, `hang`, `deadlock`, `overflow`, `race`, `oob`, `regression`, `correctness`, `accuracy`, `nan`, `corrupt`, `miscompile`, `underflow`, `bounds`, `alignment`, `barrier`, and `stride`, plus `label:bug`. Ordinary repository queries search titles. Triton queries search title/body and require AMD, ROCm or gfx text; they can still match shared/backend-independent or NVIDIA-related records. Such matches are retained for later review.

Queries are split to respect GitHub’s five-Boolean-operator limit and partitioned by date beyond the 1,000-result cap. Every result page is cached locally. The committed record index retains query membership, so leaf coverage can be checked against the manifest without rerunning the search. All 64 earlier records are explicitly retained, including previously excluded sources.

This scope does not find bugs with unrelated titles/labels, unpublished reports, every AMD compiler/runtime project, or every recursively linked issue. A created-date cutoff does not freeze later edits or moving PR heads. Original commits and source blobs are pinned in follow-up evidence where inspected; other records still require a faulty/fixed revision pair before task construction. Public reports—including AI-assisted reports—are evidence to examine, not ground truth to accept automatically.

## Files and commands

- `manifest.json`: exact totals, query coverage, archive hashes and collection limitations.
- `OWNER--REPO.md`: every retained record, with state and patch availability.
- `OWNER--REPO.jsonl.gz`: source descriptions, metadata, discussions, diffs and inline comments where collected.
- `followups.jsonl.gz` and `followup-index.json`: 88 additional original-commit, selected-file, compiler-source and license responses.
- `review-ledger.json`, `DEEP_REVIEW.md`, `DESIGN_MAP.md`: authored technical assessments and task-design implications.
- `author-checks.json`: six independent CPU checks of sparse defaults/packing, scale range, allocation alignment, packed bounds and MoE launch units. These are not GPU reproductions.
- `collection-history.json`: recovered collection errors and outstanding work.
- `licenses/` and `ATTRIBUTION.md`: upstream notices and evidence attribution.

From the repository root:

```bash
python3 research/read_bug.py ROCm/aiter 6598
python3 research/read_bug.py ROCm/aiter 3078 --field diff
python3 research/read_bug.py triton-lang/triton 11696 --field discussion
python3 research/author_checks.py
python3 -m unittest discover -s tests -p test_research_collector.py -v
```

The existing cache is `/home/shijyang/amd-bug-collection-cache/`. Resume patch and inline-comment collection with the existing `gh` login; credentials are never placed in these archives:

```bash
python3 research/collect_github_bugs.py collect --workers 5
python3 research/collect_github_bugs.py pack
```

For a fresh collection, use `all` or run `search`, `metadata`, `discussions`, `collect`, and `pack` separately, supplying `--cache` and `--output` as needed. Search coverage, collection completeness, substantive review, and GPU task validation are separate states. Do not expose this answer-bearing research archive as default repair-agent input.
