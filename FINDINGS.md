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
