# Manual patch analysis

These are observations of saved episodes, not new scoring rules. Every episode
is retained; no patch or prompt is retuned after inspecting these results.

## November 20: Sonnet's sole final failure, amd041

All 324 Sonnet episodes are complete, with one numerical failure in
`one_response / amd041`. Its final source compiles and executes, but fails
visible configurations 02 and 03 and all three held-out configurations.
Only the constant-input visible configuration passes. All three repetitions
agree; for example, visible-02 has 56 mismatched elements in each repetition,
including an actual difference of −3 where the CPU reference expects +3.

The task specifies the previous-lane difference within each 16-lane row,
with zero at both endpoints. The proposal changes the faulty DPP control
from `0x101` to the healthy source's `0x111`, but also changes the final
`__builtin_amdgcn_mov_dpp` argument from `false` to `true`. The separate,
passing self-review proposal uses `0x111` with `false`. The passing no-report
and feedback proposals instead compute `x[tid] - x[tid - 1]` for interior
lanes, removing DPP from the source.

This is a concrete case where source-level resemblance to the reference repair
does not guarantee a numerical pass. The observed difference warrants later
compiler/ISA inspection; these saved traces alone do not prove why the final
boolean argument or instruction lowering changes the result. Keep the scored
failure unchanged. No new GPU execution or performance measurement was made.

Evidence: the four `Claude-Sonnet-5-5-e2b61886/amd041` episode folders and
their `evaluation/patches/` diffs; failed source SHA-256
`9c320a4e74d397422d708ce1ac9c4064acd648cd3749dc485b5db072e8a3bcce`.

## ch001: localization failure versus an alternative layout repair

**GPT-oss-20B / no_report / ch001:** final patch compiles and executes, but fails
12 of 14 configurations (all three repetitions per configuration). Only the
zero-input and entirely empty-attention-row configurations pass. The response
claims an overflow in probability-workspace sizing and changes
`m * p.ss * 2` to `m * p.ps * 2`. In the supplied `Plan`, `ss` rounds the key
count to 32 and `ps` rounds it to 16, so `ss >= ps`: the original allocation
is conservative, not undersized on that account. The patch leaves all four
faulty MFMA operand readers unchanged. This is a missed root cause with an
unsupported explanation, not a formatting or compilation failure.

**Claude-Sonnet-5-5 / self_review / ch001:** both the first and selected third
proposal pass all 14 configurations. The model identifies the disagreement
between swizzled LDS stores and unswizzled operand reads in both `scores` and
`project`. It repairs the producers to write unswizzled tiles instead of
restoring the readers' XOR addressing. MFMA stays present. This is a valid
alternative consistency repair, despite not matching the reference patch and
editing lines outside the injected consumer changes. The third response also
widens address arithmetic and adjusts workspace sizing/alignment; the tests do
not establish that those extra changes are necessary. No latency was measured,
so the effect of removing the LDS swizzle on performance is unknown.

Evidence:

- `evaluation/patches/no_report/GPT-oss-20B-2413ee24/ch001/faulty.diff`
- `evaluation/patches/self_review/Claude-Sonnet-5-5-e2b61886/ch001/faulty.diff`
- Raw responses, final reports, and first-proposal post-hoc report are in the
  matching folders under `runs/ablation-mi250-20261118/episodes/`.

These two observations use different models and policies. They cannot isolate
the effect of the initial failure report. That comparison uses the matched
conditions after more episodes complete.

## ch001: failed scalar rewrite and a compiler-feedback recovery

**GPT-oss-20B / one_response / ch001:** with the initial failure report, the
model replaces the MFMA implementation with scalar GPU loops. Eight of 14
configurations pass; six fail. Inspection finds two introduced defects in its
new softmax: it takes the row maximum only from thread zero's assigned elements,
and writes probabilities only for `threadIdx.x < p.ps` without a loop over
columns beyond the 128-thread block. The latter leaves probability entries
unwritten for wider rows. This is a different failure from the no-report
episode's missed LDS mismatch. One pair does not establish that the report
systematically changes repair strategy.

**GPT-oss-20B / feedback / ch001:** the first proposal replaces MFMA with scalar
GPU dot products but does not compile: it uses `static_cast` from `char*` to
`float*` / `_Float16*`. Compiler diagnostics prompt a revision using
`reinterpret_cast`, and the selected second proposal passes all 14
configurations. This is a **compilation recovery**, not observed recovery from
a numerical error in an executed first patch. It also does not demonstrate
that the model localized the original LDS defect; its explanation blames the
MFMA implementation without identifying the writer/reader mismatch.

The passing final source raises a separate review concern. In `scores`, the
loop loads `k[c * p.ks + k_dim]` before checking `c < p.n` at the output store.
The grid rounds columns to 16, so source-level lanes with `c >= p.n` can form
out-of-range addresses. The numerical score remains unchanged. Compiler
predication or elimination could prevent an actual device read; generated ISA
or a dedicated memory-access check is needed before claiming an executed
out-of-bounds access. This is a static-review flag, not a proven GPU fault.

Final source SHA-256:
`3c8d7547bc45eb2f408c9a07efbcbc52b597484b31ebef9c40346641115e6d97`.
Evidence lives under the corresponding `one_response` and `feedback` folders
for `GPT-oss-20B-2413ee24/ch001`, including both response texts and the initial
compiler report.

## ch001: self-review introduces an AMD interface incompatibility

**GPT-oss-20B / self_review / ch001:** proposal one omits the required fenced
code block and is not executed. Generic self-review produces accepted code
formatting in proposals two and three without formatting feedback. The selected
third proposal fails compilation: `__shfl_sync(0xffffffff, global_max, 0)`
provides a 32-bit mask, while the pinned HIP header explicitly requires a
64-bit mask. The model has introduced an AMD portability error while attempting
to replace the original layout-dependent implementation. No numerical behavior
is measured for that final patch. The absence of execution feedback matters
for interpreting this trace, but these independent policies do not share the
same initial proposal and are not a controlled branch from one patch.
# November 19: recovery interpretation at the 129-episode checkpoint

This inspection uses saved responses and reports only; no patch is rerun.

Across all 129 episodes, the six successful first-to-final recoveries comprise
two initially empty length-limited responses, two other invalid submissions,
one compilation failure, and one numerical failure. The derived report now
records these categories automatically without changing scores.

The numerical recovery is GPT-oss-20B feedback on `ch008`. Its first proposal
fails visible configurations 01 and 03. The second changes the normalized
output index from `norm[row * p.pitch + col]` to
`norm[row * p.cols + col]`, while keeping the padded pitch for workspace
accesses. This matches the contract's contiguous FP16 output and passes all
final inputs. The saved diff establishes correction of that indexing error;
it does not establish a performance benefit or a broader success probability.

- Qwen's two self-review successes (`ch007`, `ch008`) both start with an empty
  response at the 16,384-token cap. Both second proposals contain code, and
  their selected third proposals pass. These are recoveries from a missing
  initial submission; the first-to-final metric alone does not demonstrate
  correction of an executed numerical bug. The second proposals were not
  scored by this policy, so no claim is made about their correctness.
- GPT-oss-20B's `ch004` self-review success likewise starts with an invalid
  submission. By contrast, its independent feedback episode on the same task
  remains numerically wrong after three proposals (all 14 final configurations
  fail). This illustrates why matching tasks is necessary but does not turn
  independent starting generations into a controlled branch comparison.
- GPT-oss-20B `ch003` succeeds on the first proposal in its feedback episode;
  its separate self-review episode fails nine final configurations. The
  feedback episode's win did not require an execution-feedback revision.
- GPT-oss-20B `ch009` self-review passes on both the first and selected third
  proposals. Its independent feedback episode has an invalid first submission,
  a failed process on proposal two, and numerical failure on proposal three
  (12 of 14 configurations). The aggregate policy totals should be accompanied
  by these different failure paths.

Evidence: `runs/ablation-mi250-20261118/episodes/{self_review,feedback}/`
under the corresponding model slug and case ID, especially `result.json`,
`attempt-*/{attempt,response}.json`, and `final.json`.
