# Repair trace review

Findings here supplement the frozen numerical scores; they do not redefine them.

## GPT-oss, feedback, ch006

The first proposal replaced BF16 MFMA with a scalar GPU GEMM using 256 threads
and distinct output ownership. In doing so it introduced an incorrect physical
row-count calculation for grouped A/B prefixes. Visible cases 01 and 03 failed
with 646 and 1,580 mismatching elements, while 02 and 04 passed. The second patch
corrected A's physical rows to `ta ? previousK : M` and B's to
`tb ? N : previousK`. All visible and hidden checks then passed.

This demonstrates feedback correcting a regression introduced by an alternative
implementation. It does not show that the model recovered the intended MFMA
mapping. The alternate GPU algorithm is allowed by the contract. Its comments
call the group offsets bytes even though its pointer arithmetic uses element
offsets; narrative diagnosis is not part of the numerical score.

Evidence: `runs/challenge-mi250-20261113/episodes/feedback/GPT-oss-120B-777cc15d/ch006/`.

## GPT-oss, feedback and one-response, ch001

The first proposal diagnosed a probability-workspace pitch problem: it treated
the larger allocation capacity as evidence that rows must use that larger pitch.
An allocation can safely exceed the logical layout's required size. The patch
changed producer/consumer probability pitches consistently but left the actual
LDS swizzle/operand disagreement untouched. The second proposal adjusted the
softmax empty-row handling and again left both MFMA operand readers unchanged.
All three proposals failed visible cases 01/03/04 with 135/303/20 mismatches,
while the zero-input case passed. The final patch failed 12 of 14 configurations.
The independently sampled one-response run also failed the same 12 configurations.
Both terminal failures were numerical, with completed, untruncated responses and
successful compilation/execution. This is a plausible incorrect fault localization
inside a complete pipeline that the available feedback did not resolve.

Evidence: `runs/challenge-mi250-20261113/episodes/feedback/GPT-oss-120B-777cc15d/ch001/`.

## GPT-oss, feedback, ch005

The first proposal left the unaligned split extent unchanged and instead altered
the transposed-B LDS layout, an incorrect localization. After failing visible
checks it replaced MFMA with a scalar GPU implementation that masks every
individual K element at its partition endpoint. That alternate algorithm permits
the unaligned partition boundaries and passes all final inputs. The numerical
recovery is valid under the contract, but it is not evidence of recovering the
intended tile-alignment repair or preserving MFMA performance.

Evidence: `runs/challenge-mi250-20261113/episodes/feedback/GPT-oss-120B-777cc15d/ch005/`.

## Codex, one-response, ch009

The model asserted that quantization scales should be computed before rounding
the normalized values to FP16. The supplied contract explicitly defines `h` as
the rounded FP16 value and uses `max(abs(h))` for the scale. Its patch changed the
intermediate to FP32 while leaving the actual ds_bpermute byte-address error
unchanged. It compiled and ran but failed all 12 nonzero configurations; the two
zero configurations passed. This is both a contract misinterpretation in the
explanation and an unsuccessful fault localization. Explanations remain outside
the numerical score.

Evidence: `runs/challenge-mi250-20261113/episodes/one_response/gpt-5-3-codex-a3da4ff8/ch009/`.

The separate Codex feedback run also left the ds_bpermute argument in lane units
in all three proposals. All three compiled and executed but failed visible
checks. Its final numerical score remained a failure.

## GPT-oss, feedback, ch009: interface recovery

The first response included `<cfloat>`, outside the explicitly listed header
allowlist, and was rejected before GPU execution. The second used permitted
headers and a shuffle-based maximum reduction and passed all final checks.
Count this as an interface recovery, not demonstrated numerical improvement from
the first patch: the first patch was never executed under the frozen protocol.

## Codex, self-review, ch004: numerical regression

The first patch corrected both group prefixes and passed all 14 configurations
when scored after the conversation. The second proposal retained the same source.
The third proposal changed only the A-group extent from
`(ta ? kg : m) * ((ta ? m : kg) + pad)` to
`(ta ? m : kg) * ((ta ? kg : m) + pad)`. The latter uses the wrong physical row
count for the specified storage orientation. Its final patch failed eight of
14 configurations, including visible-01/03 with 646/1,581 mismatches. All three
responses were accepted by the interface; the final patch compiled and ran.
This is a within-conversation regression without execution feedback, not a
comparison of independent samples. No model received the first patch's post-hoc
score. The frozen rule selects the third patch and retains the failure.

Evidence: `runs/challenge-mi250-20261113/episodes/self_review/gpt-5-3-codex-a3da4ff8/ch004/`.

## Sonnet, feedback, ch001: alternative GPU algorithm

The first patch replaced both MFMA matrix products with scalar dot products,
using one GPU thread per output element and preserving the softmax intermediate
rounding. It passed all configurations. This avoids the faulty LDS readers and
is permitted by the supplied contract. No timing measurement establishes whether
it is an acceptable production replacement. Reviewed thread/block indexing gives
one writer per output in these replacement stages; numerical checks alone do
not establish general race freedom.

Evidence: `runs/challenge-mi250-20261113/episodes/feedback/Claude-Sonnet-5-5-e2b61886/ch001/`.

## GPT-oss, self-review, ch004 and ch005: two different recoveries

For ch004, the first proposal recognized variable group K but incorrectly used
transposed row counts in both physical buffer prefixes. Its post-hoc execution
failed ten of 14 configurations. Self-review rewrote the prefix calculation as
explicit transposed/nontransposed cases, retaining MFMA, and the third proposal
passed. This is a numerical recovery without new execution feedback.

For ch005, the first scalar-GEMM proposal used the unavailable intrinsic
`__builtin_amdgcn_cvt_f32_bf16`, and its post-hoc compilation failed. The final
proposal uses a 16-bit left shift and bit cast for BF16 conversion and passed.
This is a compilation recovery, not a demonstrated numerical recovery from the
first patch. Both outcomes must be included when comparing self-review with
execution feedback.

Evidence: `runs/challenge-mi250-20261113/episodes/self_review/GPT-oss-120B-777cc15d/ch004/`
and the sibling `ch005/` directory.

## GPT-oss, feedback, ch007: precision changes miss wave-width fault

All three proposals compiled and failed visible-01/03 with 2,841/9,363
mismatches. The final source increases statistics accumulation precision and
rewrites the output stages but retains `d=16` and width-32 shuffles in
`wave_sum`. It fails eight of 14 final configurations. The separate one-response
episode passes this task, so their contrast cannot be described as a regression
caused by feedback: they start from independently generated patches.

Evidence: `runs/challenge-mi250-20261113/episodes/feedback/GPT-oss-120B-777cc15d/ch007/`.

## GPT-oss, self-review, ch001: terminal AMD-specific compilation failure

The final proposal calls `__shfl_xor_sync(0xffffffffu, ...)`. The pinned HIP
headers require a 64-bit mask and reject this 32-bit unsigned literal with a
static assertion. Count this as a compilation failure, not a numerical failure
or infrastructure error. No execution feedback was available during self-review.
The separate one-response and feedback failures on ch001 were numerical.

## Completed-run static review and repeatability checks

All 81 final submissions were screened for missing explicit thread indexing,
selected file/process APIs, host/device transfers, and removal of MFMA or
`ds_bpermute`. None triggered the first three markers. Of the 69 passing final
submissions, 19 removed MFMA and seven removed `ds_bpermute`; these two sets are
disjoint because the operations occur in different pipelines. Instruction
removal is permitted and does not change the numerical score. These markers
cannot rule out all host-side computation, hard-coded answers, races, or other
semantic problems; targeted manual reviews above are narrower than a proof.

The complete audit found seven executed configurations with different output
hashes across repeats. Each also had numerical failures; no otherwise-passing
configuration was rejected solely for bitwise instability. This can occur in
incorrect candidates with invalid internal reads even when allocation guards
remain intact. The available evidence does not establish the exact cause of
all seven unstable outputs. All input/output/workspace guard checks passed.
