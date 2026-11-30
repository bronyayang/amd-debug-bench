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
