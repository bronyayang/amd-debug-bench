# Operator challenge and feedback comparison

This extension follows the completed 72-task evaluation, whose final numerical
scores saturated. It preserves those tasks, prompts, scores and evidence.

Build nine candidate tasks across three complete GPU pipelines: strided masked
FP16 attention, grouped BF16 split-K GEMM, and residual layer normalization with
dynamic quantization. Each package includes the full pipeline and operation
contract, without identifying the faulty stage or explaining the injected edit.
Tasks share pipelines and are not nine independent production bug families.
They are authored adaptations of mechanisms from the existing PR investigation,
not verbatim upstream reproductions. Difficulty remains unmeasured until frozen
evaluation; L2/L3 continue to describe repair scope.

Use an independent CPU reference, FP16/BF16 storage, irregular dimensions,
physical strides, partial tiles, empty attention rows, nontrivial epilogues and
workspace poisoning. Verify healthy, injected and restored sources on MI250.
Validate declared failing and nonfailing configurations before packaging. Retain
construction failures and corrections. Do not make model calls until the task
packages, references, checker, prompts and comparison protocol are frozen.

Compare three conditions with the same three Gateway deployments used previously:

1. One response: a fresh standalone request with one proposed patch.
2. Self-review: exactly three proposed patches; after proposals one and two,
   request review without running tests or returning formatting/diagnostic
   feedback. Score the third submission, including regressions and malformed
   output. No best-of-three selection.
3. Execution feedback: at most three proposals, with visible compiler/test or
   formatting feedback. Stop at the first visible pass, then score that patch.

All conditions receive the same initial task information and initial failure
report, no AMD note, no browsing tools, no solution, and no hidden tests. Each
response has a 16,384 output-token cap and provider-default sampling settings.
The conditions use distinct conversations. Report actual token use because
early stopping changes the realized budget. Hidden scoring happens only after
the condition's final submission. Interleave conditions and model deployments
in a recorded deterministic shuffled order. One run per task/model/condition
gives descriptive results, not stable success probabilities.

Preserve transport failures and unknown billing. Do not resample completed
failures or tune tasks against final model outcomes. Report numerical passes,
first-response and final outcomes, regressions, compiler versus formatting versus
numerical failures, usage and review concerns separately. No speed requirement
is added in this version. Alternative correct GPU algorithms remain allowed;
numerical checks and static review do not establish race freedom.
