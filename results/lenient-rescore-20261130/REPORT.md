# WaveFix: frozen lenient-extraction rescoring

The original seven-deployment scores and paper are unchanged. No model calls were made, and no extracted implementation was completed or repaired. These are descriptive post-hoc results from saved responses.

## Frozen protocol and provenance

Local branch: `lenient-rescore-20261130`. Rules/scoring commit: `138a30dd672f4251f153e02c3126c1875e8c2f8e`. This commit preceded all GPU source executions. Rules, original scoring sources, task definitions, and prepared extraction inputs passed SHA-256 checks before scoring and during this analysis. Results are uncommitted and nothing was pushed.

The exact committed protocol and extraction implementation are reproduced at the end of this report. `freeze.json` contains their hashes, `input_provenance.json` hashes the original evidence, and `extractions.json` records every candidate before GPU execution. `candidate_checks.csv` records source-check rejections. Whitespace stripping means boundary whitespace only; internal whitespace is retained for candidate identity.

## Sanity checks

- Original table: 2,268 unique episodes; all 28 deployment/policy score cells reproduced. Pooled original successes: 427, 442, 486, 536.
- Set A: 131 episodes / 65 tasks; policies 45, 54, 24, 8; deployments Haiku 71, DeepSeek 45, Gemini 11, GPT-oss 4.
- Set B: 36 episodes / 28 tasks; policies 24, 8, 4, 0; deployments Gemini 34, GPT-oss 1, Kimi 1; finish reasons length 22, content_filter 13, stop 1.
- All 167 selected proposals replay the original exact extraction error, selected `attempt.json` records `invalid_patch`, and `final.json` records `no_valid_patch`. Single-response policies select proposal 1, self-review proposal 3, and feedback the last proposal.
- All task definition and scoring-source hashes match both frozen evaluation manifests. All 1,701 self-review proposal histories match the saved prompts, with no compilation/test or extraction-error feedback.

| Control task | Implementation group | Original → rescored | Test invocations |
|---|---|---|---|
| amd001 | compact | pass → pass | 27 |
| amd059 | operator | pass → pass | 30 |
| ch001 | pipeline | pass → pass | 42 |

Hardware and environment: MI250 (`gfx90a`) on c14-08; original ROCm/PyTorch/compiler and all recorded HIP header hashes verified. See `environment.json`, `launch-host.json`, and image-restoration evidence. The unchanged `ablation.runner.run_isolated` runs all visible and heldout configurations with three trials, original tolerances/guards, 90-second compile and 150-second worker limits. Pass is exactly `harness.passed(report, case_id, "all")`. Visible checker failures (including integrity/stability failures) use the requested `numerical_fail_visible` label, with detailed failed checks retained. No selected or non-selected candidate failure was retried. The earlier infrastructure-failed control was preserved and rerun only after the user authorized temporary-storage cleanup, before any candidate scoring.

## Set B classification before extraction

| Primary cause | length | content_filter | stop | Total |
|---|---|---|---|---|
| unclosed_fence | 17 | 3 | 0 | 20 |
| unrecognized_label | 1 | 0 | 0 | 1 |
| no_fence | 4 | 10 | 1 | 15 |
| other | 0 | 0 | 0 | 0 |

`set_b_classification.csv` records response characters, reported completion tokens, and a brace-balance heuristic for every response. Positive brace balance after the last opener suggests an unfinished scope, not necessarily an unfinished function. A lone bare fence is treated as an opener; missing preceding code is never reconstructed. Cause describes the saved response structure; finish reason is recorded independently.

## Selected-proposal outcomes

Tables count each episode once, using the predeclared primary candidate. Alternative candidate outcomes appear only in sensitivity analysis. Cells absent from a table have zero rejected episodes; all other deployments/policies remain in the original-score denominator.

### Set A

| Deployment | Policy | Rejected | Valid | Pass | Visible pass / hidden fail | Visible fail | Runtime | Compile | No valid block |
|---|---|---|---|---|---|---|---|---|---|
| GPT-oss-20B | no_report | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| GPT-oss-20B | one_response | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| gemini-3.8-flash | no_report | 4 | 3 | 2 | 0 | 0 | 0 | 1 | 1 |
| gemini-3.8-flash | one_response | 6 | 2 | 2 | 0 | 0 | 0 | 0 | 4 |
| gemini-3.8-flash | self_review | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| DeepSeek-V4-Pro | no_report | 19 | 17 | 12 | 1 | 2 | 0 | 2 | 2 |
| DeepSeek-V4-Pro | one_response | 14 | 13 | 12 | 0 | 1 | 0 | 0 | 1 |
| DeepSeek-V4-Pro | self_review | 10 | 9 | 7 | 0 | 1 | 1 | 0 | 1 |
| DeepSeek-V4-Pro | feedback | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| Claude-Haiku-4-5 | no_report | 21 | 21 | 14 | 0 | 6 | 0 | 1 | 0 |
| Claude-Haiku-4-5 | one_response | 31 | 29 | 23 | 0 | 4 | 0 | 2 | 2 |
| Claude-Haiku-4-5 | self_review | 13 | 13 | 11 | 0 | 2 | 0 | 0 | 0 |
| Claude-Haiku-4-5 | feedback | 6 | 6 | 0 | 0 | 6 | 0 | 0 | 0 |

### Set B

| Deployment | Policy | Rejected | Valid | Pass | Visible pass / hidden fail | Visible fail | Runtime | Compile | No valid block |
|---|---|---|---|---|---|---|---|---|---|
| Kimi-K3.1-Pro | no_report | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| GPT-oss-20B | no_report | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| gemini-3.8-flash | no_report | 22 | 3 | 0 | 0 | 0 | 0 | 3 | 19 |
| gemini-3.8-flash | one_response | 8 | 1 | 0 | 0 | 0 | 0 | 1 | 7 |
| gemini-3.8-flash | self_review | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |

## Policy interpretation and adjusted selected success

No report and one response each generate one proposal; their lenient results are valid selected-score counterfactuals. Self-review selects the third proposal and receives only the following fixed review request:

> Review your previous implementation against the operation contract. No compilation or test results are available. Return your best complete kernel.hip in exactly one fenced C++ block, even if unchanged.

The saved self-review prompts and runner confirm that no extraction error or GPU result enters subsequent prompts. Under a lenient parser the saved response sequence would therefore be identical, so the selected third-proposal result is a valid counterfactual. Feedback does receive extraction errors; accepting an earlier proposal could change execution, feedback, stopping, and later responses. The eight feedback last-proposal rescoring results are **not counterfactuals**, and are excluded from all adjusted scores.

### Set A only

| Deployment | No report: old → new | One response: old → new | Self-review: old → new |
|---|---|---|---|
| Claude-Sonnet-5-5 | 81 (100.0%) → 81 (100.0%) | 80 (98.8%) → 80 (98.8%) | 81 (100.0%) → 81 (100.0%) |
| gpt-5.5 | 80 (98.8%) → 80 (98.8%) | 81 (100.0%) → 81 (100.0%) | 80 (98.8%) → 80 (98.8%) |
| Kimi-K3.1-Pro | 80 (98.8%) → 80 (98.8%) | 81 (100.0%) → 81 (100.0%) | 81 (100.0%) → 81 (100.0%) |
| GPT-oss-20B | 59 (72.8%) → 60 (74.1%) | 65 (80.2%) → 68 (84.0%) | 66 (81.5%) → 66 (81.5%) |
| gemini-3.8-flash | 36 (44.4%) → 38 (46.9%) | 58 (71.6%) → 60 (74.1%) | 67 (82.7%) → 68 (84.0%) |
| DeepSeek-V4-Pro | 47 (58.0%) → 59 (72.8%) | 47 (58.0%) → 59 (72.8%) | 61 (75.3%) → 68 (84.0%) |
| Claude-Haiku-4-5 | 44 (54.3%) → 58 (71.6%) | 30 (37.0%) → 53 (65.4%) | 50 (61.7%) → 61 (75.3%) |
| Pooled | 427 (75.3%) → 456 (80.4%) | 442 (78.0%) → 482 (85.0%) | 486 (85.7%) → 505 (89.1%) |

### Sets A and B

| Deployment | No report: old → new | One response: old → new | Self-review: old → new |
|---|---|---|---|
| Claude-Sonnet-5-5 | 81 (100.0%) → 81 (100.0%) | 80 (98.8%) → 80 (98.8%) | 81 (100.0%) → 81 (100.0%) |
| gpt-5.5 | 80 (98.8%) → 80 (98.8%) | 81 (100.0%) → 81 (100.0%) | 80 (98.8%) → 80 (98.8%) |
| Kimi-K3.1-Pro | 80 (98.8%) → 80 (98.8%) | 81 (100.0%) → 81 (100.0%) | 81 (100.0%) → 81 (100.0%) |
| GPT-oss-20B | 59 (72.8%) → 60 (74.1%) | 65 (80.2%) → 68 (84.0%) | 66 (81.5%) → 66 (81.5%) |
| gemini-3.8-flash | 36 (44.4%) → 38 (46.9%) | 58 (71.6%) → 60 (74.1%) | 67 (82.7%) → 68 (84.0%) |
| DeepSeek-V4-Pro | 47 (58.0%) → 59 (72.8%) | 47 (58.0%) → 59 (72.8%) | 61 (75.3%) → 68 (84.0%) |
| Claude-Haiku-4-5 | 44 (54.3%) → 58 (71.6%) | 30 (37.0%) → 53 (65.4%) | 50 (61.7%) → 61 (75.3%) |
| Pooled | 427 (75.3%) → 456 (80.4%) | 442 (78.0%) → 482 (85.0%) | 486 (85.7%) → 505 (89.1%) |

### Feedback remains unchanged

| Deployment | Original and retained success | Rejected selected responses | Last-proposal lenient passes (not counterfactual) |
|---|---|---|---|
| Claude-Sonnet-5-5 | 81 (100.0%) | 0 | 0 |
| gpt-5.5 | 81 (100.0%) | 0 | 0 |
| Kimi-K3.1-Pro | 81 (100.0%) | 0 | 0 |
| GPT-oss-20B | 74 (91.4%) | 0 | 0 |
| gemini-3.8-flash | 75 (92.6%) | 0 | 0 |
| DeepSeek-V4-Pro | 78 (96.3%) | 2 | 1 |
| Claude-Haiku-4-5 | 66 (81.5%) | 6 | 0 |
| Pooled | 536 (94.5%) | 8 | 1 |

## Candidate-choice sensitivity

For selected proposals, 45 responses have several differing valid candidates. Candidate choice changes the outcome category in 8 responses and pass/fail in 5. In 0 responses the last valid candidate fails while another passes. The primary rule is retained for every score; no best-candidate selection is used.

For nonselected proposals, 45 responses have several differing valid candidates. Candidate choice changes the outcome category in 12 responses and pass/fail in 9. In 3 responses the last valid candidate fails while another passes. The primary rule is retained for every score; no best-candidate selection is used.

`sensitivity.csv` lists all such responses and each candidate outcome. Primary candidate selection was fixed before GPU execution; alternatives never enter adjusted rates.

## Optional non-selected-proposal extension

After the required selected phase completed cleanly, the same frozen rules scored every non-selected proposal rejected for multiple recognized blocks or no complete recognized block: 178 proposals (147 A, 31 B). The selected and non-selected CSVs are separate; non-selected outcomes do not change selected scores. Empty responses classified as `empty` by the original analyzer are outside these two rejection classes.

| Policy | Set | Non-selected rejected | Valid candidate | Pass |
|---|---|---|---|---|
| self_review | A | 88 | 82 | 64 |
| self_review | B | 13 | 3 | 0 |
| feedback | A | 59 | 53 | 41 |
| feedback | B | 18 | 3 | 0 |

### First proposals (selected single-response proposals plus non-selected proposals)

Every first proposal precedes extraction/test feedback. These are valid first-proposal counterfactual outcomes under each policy, including feedback. They do not justify changing later selected feedback outcomes.

| Policy | Set | Rejected first proposals | Valid | Pass | Visible pass / hidden fail | Visible fail | Runtime | Compile | No valid block |
|---|---|---|---|---|---|---|---|---|---|
| no_report | A | 45 | 42 | 29 | 1 | 8 | 0 | 4 | 3 |
| no_report | B | 24 | 4 | 0 | 0 | 0 | 0 | 4 | 20 |
| one_response | A | 54 | 47 | 40 | 0 | 5 | 0 | 2 | 7 |
| one_response | B | 8 | 1 | 0 | 0 | 0 | 0 | 1 | 7 |
| self_review | A | 58 | 54 | 41 | 0 | 10 | 0 | 3 | 4 |
| self_review | B | 10 | 3 | 0 | 0 | 0 | 0 | 3 | 7 |
| feedback | A | 51 | 46 | 35 | 1 | 9 | 0 | 1 | 5 |
| feedback | B | 14 | 2 | 0 | 0 | 0 | 0 | 2 | 12 |

## Plain reading

Lenient extraction recovers passing kernels from 89 of 131 multiple-block responses and 0 of 36 responses with no complete recognized block, using the predeclared primary candidate. Pooled one-response success changes from 442 (78.0%) to 482 (85.0%), and self-review from 486 (85.7%) to 505 (89.1%), when both sets are included. With feedback held at its original 536 (94.5%), its descriptive advantage over self-review changes from 50 repairs (8.8 percentage points) to 31 repairs (5.5 points). These results separate recoverable submission-format failures from sources that still fail compilation or the kernel checks; they do not reconstruct feedback trajectories under a different parser.

## Files and preservation

`episodes.csv`: selected primary/sensitivity sources, plus a no-valid-block row for each unrecovered response. `nonselected_episodes.csv`: optional extension. `candidate_checks.csv`: every candidate and source-check reason. `set_b_classification.csv`: response-level classification and truncation heuristic. `selected_summary.csv`, `nonselected_summary.csv`, `adjusted_scores.csv`, `sensitivity.csv`, and `first_proposals.csv`: descriptive analysis tables. `collected/` contains per-source evaluator reports, process logs, compiler diagnostics, and completion markers. `sources/` preserves the exact normalized submitted bytes and SHA-256 identities. `released.json` verifies that the owned scoring container was removed.

The first setup attempt on c06-33 matched userspace versions but failed GPU memory allocation before any benchmark/control source ran; its owned container was released and the diagnostics are retained in `setup-c06-33/`. The first c14-08 control attempt encountered an lld bus error while the root filesystem and compiler temporary storage had zero available space. That failed attempt and stopped report are preserved in `failed-control-attempt/`. After the user authorized cleanup, an inactive 32.4 GiB `/tmp/verify` directory was backed up to shared storage, verified by per-file SHA-256 checks, then removed; see `tmp-cleanup/`. All three controls were rerun in a fresh workspace with the same frozen sources before scoring candidates. Scoring used c14-08 with the exact original image ID. The original result files, frozen benchmark/scoring source files, and paper were not edited. Four pre-existing dirty ablation analysis/progress files remain outside this work. Only extraction/protocol code was committed locally; results and orchestration are uncommitted.

## Exact committed protocol

# Pre-GPU lenient extraction protocol

No model calls, source completion, code repairs, or original-score changes.
The selected response is proposal 1 for single-response policies, proposal 3
for self-review, and the last saved proposal for feedback.

Rule A applies the exact regular expression and flags in `harness.extract_kernel`:
`r'```(?:cpp|c\+\+|hip|c)?[ \t]*\n(.*?)```'`, with `re.S | re.I`.
Its matches, in response order, are the candidate bodies.

Rule B scans Markdown fence lines in response order. Opening fences consist of
optional horizontal whitespace, at least three backticks or tildes, and any
information string. A closing line has optional horizontal whitespace, the
same marker character repeated at least as often as the opener, then only
horizontal whitespace. Labels do not restrict extraction. Each closed body's
exact substring is a candidate. An open fence at EOF contributes its body
through EOF, marked unclosed. If there are no opening fences, the entire
response is the sole candidate. Delimiter lines are excluded; incomplete
code is left incomplete. A lone fence is interpreted as an opener rather than
guessing missing prior text. No inline fence repair is attempted.

Shared S applies the original source-only checks independently: normalize with
`text.strip() + '\n'`, require `candidate_kernel(` or both `bench_launch(` and
`bench_workspace_bytes(` (the original regex accepts whitespace before `(`),
reject sources larger than 128,000 bytes, and enforce the original header
allowlist/line syntax. These checks are copied without broadening; the original
extractor stays unchanged. They are not syntactic or semantic completeness checks.

If none passes, keep rejection and record each check error. If one passes,
select it. If multiple pass, the last passing candidate is always primary.
Compare passing sources with `source.strip()`: only leading and trailing
whitespace is ignored; interior whitespace remains part of the identity key. If all keys are
identical, score the primary once. Otherwise score every other passing
candidate as a sensitivity check, including repeated sources. Never choose a
candidate using GPU scores. The original whitespace normalization is the only
source edit; preserve all substantive text, including prose inside a candidate.

Classify Set B before source checks, in this priority order: any open fence at
EOF -> `unclosed_fence`; a closed block with a non-recognized label ->
`unrecognized_label`; no fences -> `no_fence`; otherwise `other` with a note.
Record finish reason, characters, completion tokens, and brace balance of the
body after the last opener. Remove simple comments and quoted literals for
that heuristic; a positive balance suggests an unfinished scope, not proof of
an unfinished function. No opener yields an unavailable brace heuristic.

Use the frozen `ablation.runner` / `bench` scoring path, all visible and heldout
configurations, three trials, original tolerances/guards, the original gfx90a
compiler recipe and 90-second compile / 150-second worker limits. No scoring
failure is a retry reason. Score three deterministic successful original
sources first (Sonnet/no_report: amd001, amd059, ch001) and stop if any differs.
Primary success is exactly `harness.passed(report, case_id, 'all')`.
Other executed outcomes are visible-pass/hidden-fail or visible check failure
(including guard/stability failures, recorded separately in detailed reasons).
Compile and runtime errors retain raw diagnostics. Infrastructure errors stop
the run; they are not converted into kernel failures.

Only single-response and self-review selected outcomes enter adjusted scores.
Verify that self-review follow-up user messages are the frozen generic review
request and contain no formatting/execution feedback. Feedback last-proposal
results are descriptive and never enter adjusted scores.

After required selected rescoring completes cleanly, apply the same frozen
rules to rejected non-selected proposals. Keep them in separate outputs and
separately summarize first proposals, without changing original trajectories.


## Exact committed extraction rules

````python
"""Lenient rules fixed before GPU scoring. Do not revise after the freeze."""
import hashlib
import re

ORIGINAL_PATTERN = r'```(?:cpp|c\+\+|hip|c)?[ \t]*\n(.*?)```'
ALLOWED = {'hip/hip_runtime.h', 'hip/hip_runtime_api.h', 'stdint.h', 'cstdint',
           'limits.h', 'climits', 'stddef.h', 'cstddef', 'math.h', 'cmath', 'limits',
           'hipcub/hipcub.hpp'}


def source_checks(text):
    """The original extractor's source-only checks and normalization, verbatim."""
    source = text.strip() + '\n'
    legacy = re.search(r'\bcandidate_kernel\s*\(', source)
    operator = (re.search(r'\bbench_launch\s*\(', source)
                and re.search(r'\bbench_workspace_bytes\s*\(', source))
    if len(source.encode()) > 128_000 or not (legacy or operator):
        raise ValueError('The patch must contain the task kernel or operator ABI and be under 128 KB.')
    for line in source.splitlines():
        if re.match(r'\s*#\s*include', line):
            match = re.fullmatch(r'\s*#\s*include\s*<([^>]+)>\s*(?://.*)?', line)
            if not match or match[1] not in ALLOWED:
                raise ValueError('Use only HIP runtime and standard numeric headers.')
    return source


def shared(candidates):
    """Validate independently; select the last, never the best-scoring, source."""
    valid = []
    for index, candidate in enumerate(candidates, 1):
        candidate['candidate_index'] = index
        try:
            source = source_checks(candidate['text'])
        except ValueError as exc:
            normalized = candidate['text'].strip() + '\n'
            failed = []
            if len(normalized.encode()) > 128_000: failed.append('size')
            if not (re.search(r'\bcandidate_kernel\s*\(', normalized) or
                    (re.search(r'\bbench_launch\s*\(', normalized) and
                     re.search(r'\bbench_workspace_bytes\s*\(', normalized))): failed.append('ABI')
            if str(exc) == 'Use only HIP runtime and standard numeric headers.': failed.append('headers')
            candidate.update(valid=False, rejection=str(exc), failed_checks=failed)
        else:
            candidate.update(valid=True, source=source,
                source_sha256=hashlib.sha256(source.encode()).hexdigest())
            valid.append(candidate)
    # Strip boundary whitespace only; preserve interior whitespace in identity keys.
    keys = {c['source'].strip() for c in valid}
    primary = valid[-1]['candidate_index'] if valid else None
    differing = len(keys) > 1
    for c in candidates:
        c['role'] = ('primary' if c['candidate_index'] == primary else
                     'sensitivity' if c['valid'] and differing else
                     'equivalent_not_rescored' if c['valid'] else 'rejected')
    return dict(candidates=candidates, candidates_count=len(candidates), valid_count=len(valid),
                chosen_candidate_index=primary, differing_valid_candidates=differing)


def rule_a(content):
    candidates = [dict(text=m[1], start=m.start(1), end=m.end(1), unclosed=False,
                       label='original_regex')
                  for m in re.finditer(ORIGINAL_PATTERN, content, re.S | re.I)]
    return shared(candidates)


def fences(content):
    """Line-based Markdown fences; any label; preserve exact body substrings."""
    candidates=[]; opened=None; offset=0
    for line in content.splitlines(keepends=True):
        bare=line.rstrip('\r\n')
        if opened is None:
            match=re.fullmatch(r'[ \t]*(`{3,}|~{3,})([^\r\n]*)', bare)
            if match:
                marker=match[1]
                opened=dict(marker=marker, label=match[2].strip(), opening_start=offset,
                            start=offset+len(line))
        elif re.fullmatch(r'[ \t]*'+re.escape(opened['marker'][0])+r'{'+str(len(opened['marker']))+r',}[ \t]*',bare):
            candidates.append(dict(opened, text=content[opened['start']:offset],end=offset,unclosed=False))
            opened=None
        offset+=len(line)
    if opened is not None:
        candidates.append(dict(opened,text=content[opened['start']:],end=len(content),unclosed=True))
    return candidates


def classify_b(content):
    blocks=fences(content)
    if any(b['unclosed'] for b in blocks):cause='unclosed_fence'
    elif any(b['label'].lower() not in ('','cpp','c++','hip','c') for b in blocks):cause='unrecognized_label'
    elif not blocks:cause='no_fence'
    else:cause='other'
    tail=blocks[-1]['text'] if blocks else None
    # A structural heuristic, not proof that a function is unfinished.
    if tail is not None:
        clean=re.sub(r'//[^\n]*|/\*.*?\*/|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'', '',tail,flags=re.S)
        balance=clean.count('{')-clean.count('}')
    else:balance=None
    return dict(cause=cause, description=('Closed recognized-labelled fences not accepted by the original triple-backtick regex.' if cause=='other' else ''),
                brace_balance=balance, ends_mid_function_heuristic=balance>0 if balance is not None else None,
                heuristic_note='Brace balance after removing simple comments/quoted literals; positive may also mean an unfinished struct or scope. A lone fence is treated as an opening fence; no missing prefix is reconstructed.')


def rule_b(content):
    candidates=fences(content)
    if not candidates:
        candidates=[dict(text=content,start=0,end=len(content),unclosed=False,label='whole_response')]
    return shared(candidates)

````
