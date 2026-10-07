# Findings and proposal validation

## Status at implementation start

The generic Triton pilot is validated, but does not by itself establish an AMD
benchmark. This separate repository implements native HIP cases and the evaluator
needed to test whether the proposed AMD corpus is practical.

Six candidate mutations have been specified:

| ID | Mechanism | Family | Status |
|---|---|---|---|
| amd001 | 64-bit ballot narrowed to 32 bits | Wave collectives | Awaiting GPU validation |
| amd002 | Byte scaling removed from ds_bpermute address | Lane permutation | Awaiting GPU validation |
| amd003 | readfirstlane applied to a varying gather index | Lane uniformity | Awaiting GPU validation |
| amd004 | Upper-half stage omitted from reduction | Wave collectives | Awaiting GPU validation |
| amd005 | Subgroup ballot base shift omitted | Wave collectives | Awaiting GPU validation |
| amd006 | Buffer descriptor range supplied in elements instead of bytes | Buffer descriptors | Awaiting GPU validation |

The three collective mutations are related. Report six mutations in four groups,
not six unrelated bug families. Seeds and launch repetitions are test conditions.
These are controlled synthetic defects inspired by implementation constraints;
the referenced current CK/AITER source is not being declared faulty.

The original production attention defect remains a separate case study. The
buffer-range unit error above is a new, bounded synthetic case; it is not a
reproduction of the production signed-address overflow.

## Questions this validation must resolve

1. Do all healthy kernels compile and agree with independent CPU references?
2. Does every mutation fail for its intended reason, with benign controls passing?
3. Are the outcomes stable and cheap enough for repeated repair trials?
4. Can public evidence be exported without the private mutation or test answers?

Successful validation supports corpus feasibility only. Repair success, the effect
of AMD documentation, and generalization across operators remain unmeasured.

## Implementation findings — 2026-10-07

- All six candidate/control sets generate successfully and contain both exposed
  and withheld triggers plus dormant controls. The healthy and restored sources
  are byte-identical. Python and shell syntax checks pass.
- The initial mutation-reversal implementation replaced every occurrence of the
  shortened token `src`, corrupting unrelated identifiers for amd002. The local
  build assertion caught this before any GPU submission. Reversal now uses the
  recorded edit span, and all six cases pass the source audit.
- Worker processes have a 150-second limit and HIP compilation has a 90-second
  limit. Failed processes and expected wrong outputs are recorded separately.
  Repeated-output stability uses a full output hash, not only mismatch counts.
- Exports require an admitted GPU result and the same candidate-source hash.
  No native AMD case has been admitted or exported yet.
- The shared AMD reference note is drafted. It is development material, not a
  frozen evaluation condition. A scored agent loop is still to be implemented.

## GPU access blocker

The old SPUR shell stopped responding reliably. A fresh authenticated connection
also timed out before a usable shell. The configured MI300 fallback then timed
out during SSH banner exchange. No GPU job was submitted; remote file-transfer
completion is unconfirmed. This prevents compilation/execution verification of
the new HIP sources, so the six status rows above remain pending.

Next: restore cluster access, transfer/verify this repository, run the bounded
one-GPU suite, fix any actual compile or runtime failures, then export only cases
that satisfy the admission checks. The generic Triton pilot's earlier successful
GPU run is separate evidence and does not validate these native HIP kernels.
