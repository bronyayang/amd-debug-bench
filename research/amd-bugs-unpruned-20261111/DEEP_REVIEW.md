# Author research notes: unpruned collection

These notes record technical reading beyond the collection index. They do not
claim that all archived records have been reviewed, or that any new GPU task has
been validated. Earlier selection decisions remain historical; every record is
retained in this collection for later pruning.

## AITER #5480: recover the original bug before the branch merge

Source: <https://github.com/ROCm/aiter/pull/5480>.

The final PR diff was insufficient to understand this report. It compared a
branch that had merged updated main, where the reported group-size-32 failure
was already addressed. That made the claimed bug appear absent from the old
side of the final diff. Reading the PR's individual commits resolves the issue.

- Faulty parent: `ffa945f93115d21d6396e9fb16023e833b660764`.
- Original fix: `bb6604f6ec024a35017a798665c054bdd3ee6ba4`.
- Later branch merge: `e192815e9cf53684f959130b0eb1a63cdeae973b`.
- Relevant paths: `csrc/kernels/rmsnorm_quant_kernels.cu` and
  `op_tests/test_rmsnorm2dFusedAddQuant.py`.

The original faulty branch chooses 24 items per thread unconditionally when
`4096 < n <= 6144`. Its downstream requirement is that the quantization group
size be divisible by that per-thread chunk. A group of 32 is incompatible,
causing an assertion/unsupported-call failure. The original fix retains the
24-item path for ungrouped quantization and multiples of 24, then selects 16 or
8 items for other group sizes, with the choice depending on CU count.

The original tests used widths 1024, 2048, 3584, 4096, and 8192. None exercises
the broken dispatch band. The fix adds 5120 and 6144. A benchmark should vary
both width and group size around the dispatch boundaries, and preserve correct
behavior for previously working configurations. Always selecting the branch
that fixes one failing width would not establish operator correctness.

This is a recovered operator/dispatch candidate. Its observed symptom is a
runtime rejection, not necessarily silent numerical corruption. Native MX
quantization uses newer hardware; any supported-type MI250 extraction must be
labeled an adaptation. No GPU reproduction has been performed here.

The previous catalog's uncertainty is superseded by this original-commit
evidence. The general lesson is to inspect the original fix commit and its
parent before interpreting a PR's final comparison.

## AITER #2011: separate store hazards, layout, and numerical behavior

Source: <https://github.com/ROCm/aiter/pull/2011>.

- Parent: `1d18d893693742aca8a69f429969c09c6817b124`.
- Fix commit: `88326c139144fe3ae1995b22b35b63b50185c76a`.
- Read: all four changed-file patches, the PR discussion, review summary,
  and three inline review comments.

The body is an unfilled template, so the title alone does not explain the fault.
The patch makes several materially different changes:

1. The converted-vector store helper emits `s_nop 0` after each chunk store.
   Its source comment identifies a write-after-read hazard: a following
   instruction may overwrite the data VGPRs before a buffer store has finished
   reading them.
2. The helpers gain an explicit interleave-thread-count template parameter;
   call sites pass the wave size and updated conversion-type arguments.
3. Python dispatch selects CK for hidden widths above 8192 or model-sensitive
   mode, otherwise selecting the HIP implementation.
4. JIT flags set a BF16 conversion default.

The inline review asks whether a nop is needed after every chunk or only the
last. It supplies no hardware proof for either interpretation. A later user
comment reports small differences against LlamaRMSNorm that pass the operator's
1e-2 tolerance but occasionally change generated tokens. That is useful
evaluation evidence, but it does not prove those differences are the same
store hazard or establish the correct tolerance for a reduced task.

Independent compiler source supports the *existence* of a relevant AMD hazard:
LLVM's `GCNHazardRecognizer.cpp` checks whether a vector instruction overwrites
data consumed by a store wider than eight bytes. The inspected blob is
`aea37e532684caaa3a07e16f102e5dbf8ab9cc08` in `llvm/llvm-project`, path
`llvm/lib/Target/AMDGPU/GCNHazardRecognizer.cpp`.
`createsVALUHazard`, `checkUniformWindowVALUHazardsHelper`, and
`checkSOFFSETWindowVALUHazardsHelper` distinguish buffer/flat stores and SOFFSET
forms. The latter describes one wait state for an SGPR SOFFSET and two for
literal/absent SOFFSET or flat stores on the relevant subtarget; its comment
specifically cites gfx950 measurement. This does **not** establish those same
windows on MI250, or prove that the AITER compiler omitted protection.

For a benchmark extraction, first compare emitted instructions with and without
only the workaround, verify the subtarget feature gates, and demonstrate the
register overwrite on hardware. Preserve conversion, vector chunking, and
register reuse. Use distinguishable values in each stored component and vary
chunk count/width; a constant payload can hide overwritten registers. A normal
memory barrier or a global-load change addresses a different mechanism.

Keep the dispatch and rounding changes as separate research leads until their
effects are isolated. Do not claim that this one PR establishes four independent
bugs. No instruction trace or GPU failure was produced in this research pass.

## AITER #4014: commit message narrows the claimed change

Source: <https://github.com/ROCm/aiter/pull/4014>.

- Parent: `511df89ea502285573b5638967d37abc2a5dfd2d`.
- Commit: `a2f4e947a0ff85212f7522d8fc3ca28227ffd19c`.
- Read: complete small patch, commit message, available discussion.

The title/body suggests an over-read fix. However, both old and new source load
exactly `VEC_SIZE/2` scalar cos/sin elements. The change makes the local vector
types use that half-size and names it `PAIR_VEC_SIZE`. The commit message
explicitly says it keeps the existing scalar element loads that avoid tail
out-of-bounds reads. This supports a vector-storage cleanup, not a demonstrated
newly fixed over-read in this revision. An earlier two-way-kernel fix (#3078)
is a linked lead to inspect. Retain this record, with that distinction.

## CK #2656: do not invent a sum-of-squares failure

Source: <https://github.com/ROCm/composable_kernel/pull/2656>.

- Parent: `1e1ee758fad8e86be20e7eedb28d68e32845d453`.
- Commit: `60bcac36266fc42c5ac705032c761a3d600f7253`.
- Read: all four changed-file patches; no useful discussion was returned.

The patch removes `requires_special_combine` and the special partial-sum
combiner, returns wave/cross-wave reduction to the supplied reduction operator,
removes the SquareAdd test configuration, and replaces an abbreviated `auto`
parameter with an explicit function template. It does not provide a concrete
failing numerical input. Removing the SquareAdd test is particularly important:
one cannot assume that sum-of-squares remains a supported operation and call
the patch its numerical repair. Trace the original #2535 implementation and
the declared operator contract before proposing a task. Retain as an API,
template-compatibility, and reduction-contract lead.

## CK #3611: missing local prefetch needs the block-GEMM contract

Source: <https://github.com/ROCm/composable_kernel/pull/3611>.

- Parent: `fcc9372c009c8e0a23fece77b582da83b04a654f`.
- Commit: `66073fb3d4fcea266c164ac2e9cbf179ed952629`.
- Read: V2 pipeline patch and supporting metadata/review; the full V1 refactor
  and called block-GEMM implementation still need detailed tracing.

The V2 patch adds `LocalPrefetch` after LDS synchronization before the main-loop
GEMM and both tail GEMMs, changes accumulator construction, and factors window
setup into a shared implementation. The body says it fixes pipelines and adds
prefetch; the automated review describes performance. Neither alone proves
whether the omitted prefetch causes uninitialized registers, stale operands,
or only a performance loss for the relevant block-GEMM specialization.

The next evidence is the called block-GEMM's prefetch/consume contract at the
same revision. Retain the pipeline interaction lead without assigning a
numerical failure that has not been established.

## rocm-libraries #12594: global BF16 atomics lose descriptor bounds

Source: <https://github.com/ROCm/rocm-libraries/pull/12594>;
linked production report: <https://github.com/ROCm/aiter/issues/5840>.
Read the report and all four file patches, including the full new regression test.

On gfx942 the BF16 buffer-atomic API uses a global packed-BF16 atomic fallback.
Hardware buffer atomics suppress accesses beyond the descriptor range; global
atomics have no such descriptor. The old fallback checked element validity but
not the descriptor extent. The production trigger is split-K GEMM with a partial
M tile: padded rows can atomically add zero beyond C. Correct numerical results
therefore do not establish correct memory accesses. The report places C at the
end of an allocation to expose faults; moving A/B/scales there did not do so.

The repair covers both the ordinary helper and raw helper, in both legacy and
newer-Clang header implementations. The ordinary helper checks **each packed
pair**, not the whole N-element vector. Its new tests cover an in-range pair,
a pair straddling the end, a pair past the end, a negative offset, and BF16x4/x8
vectors partly inside the view. A repair that rejects the whole vector at the
boundary incorrectly discards valid pairs. A repair that checks only the first
element allows a straddling packed pair through.

There are two different useful reproductions: nonzero adds into mapped guard
storage demonstrate the helper contract cheaply; the complete GEMM's zero-add
fault requires an actual inaccessible boundary or equivalent access evidence.
Do not substitute one for the other without labeling the extraction. Preserve
both buffer-size and element-validity inputs, test raw and ordinary call paths,
and check the entire guard allocation. MI300X/MI325X match gfx942; MI250 does not
execute this exact BF16 atomic instruction path.

## AITER #4315 and #7567: XCD swizzle must be a permutation

Sources: <https://github.com/ROCm/aiter/pull/4315> and
<https://github.com/ROCm/aiter/pull/7567>. Read the failure analysis, validation
discussion, and #7567's five file patches, including the GPU regression.

For W workgroups and X XCD groups, write q=W//X, r=W%X, x=linear%X,
j=linear//X. The old map x*q+j allocates only q destinations per XCD group.
When r is nonzero, leading groups contain q+1 source workgroups and overlap
their neighbors. The correct group start is x*q+min(x,r). With W<X, the old
mapping collapses every workgroup onto tile zero.

The important operator context is that the remapped ID feeds another grouped
M/N tile mapping and MoE routing. Duplicated stage-1 writes can appear harmless;
missing tiles can also appear harmless when they contain only padding. Atomic
stage 2 double-counts duplicates. A meaningful test must route real tokens to
the tiles that are skipped, and initialize stage-1 output so unwritten rows
are observable. #7567 uses 9 tokens routed to 18 distinct experts, making a
2x18 grid (36 workgroups, not divisible by eight), and checks both stages.

Tuning often tests a bucket endpoint where the workgroup count is divisible by
eight. Other tests route all tokens to the same few experts, leaving the skipped
last block empty. Those test designs explain why a correct-looking tuning run
does not exclude this bug. Vary interior bucket token counts, expert occupancy,
swizzle on/off, and divisible/nondivisible grids in a benchmark.

#4315 is an earlier equivalent remainder correction; #7567 says it was closed
for inactivity and applies the change to newer code with a GPU test. Retain both
records with their relationship. #6598 is a separate linked lead: the host can
pad the launch grid while stage 1 reconstructs a smaller grid internally.
The arithmetic permutation can be extracted to MI250, but that does not claim
MI250 has the eight-XCD topology motivating the original tuning scheme.

## AITER #7637: aligned split ownership, not just a K mask

Source: <https://github.com/ROCm/aiter/pull/7637>. Read the report, its extended
validation discussion, and both changed-file patches.

The wrapper computes an unaligned split length while the kernel iterates whole
BLOCK_SIZE_K steps. For K=6144, 16 splits, and a 256-element block, a split owns
384 elements but reads 512. Neighboring partitions overlap. The mask uses a
global block index, whereas the pointer uses the unaligned split start, so
they no longer denote the same K elements; some contributions are doubled and
others omitted. The original comment describing only wasted work is incorrect.

The fix calls the common split planner, which aligns partition lengths and may
reduce the split count. The new tests vary split counts to make the initial
split length odd, forcing a mismatch with power-of-two block sizes, and include
both split-above-block and split-below-block regimes. A repair that only clips
at the global K endpoint does not eliminate overlap between interior splits.

The report includes MI250/gfx90a and gfx1151 fail/pass measurements, but with
the architecture's non-atomic GEMM configs installed as atomic configs because
those targets do not ship the atomic config directory. That setup change is
essential reproduction metadata, not a detail to omit. The shipped affected
buckets are gfx950; their latency was not measured in that report. These are
upstream measurements, not our GPU runs.

A benchmark should keep the wrapper and kernel's separate indexing expressions,
exercise aligned and unaligned partitions, and account for atomic summation
order in its reference tolerance. The source also identifies an unexamined
batched-BF16 Gluon wrapper with similar arithmetic; retain that as a lead rather
than declaring another proven bug.

## rocm-libraries #9176: XF32 precision and instruction scheduling

Source: <https://github.com/ROCm/rocm-libraries/pull/9176>. Read the description,
substantive generator hunks, numerical/bias checks, and rounding gate; other
client-test changes remain available in the archive for further review.

The report says native gfx942 XF32 MFMA truncates operand mantissas, producing
coherent magnitude bias. The generator adds integer 0x1000 to FP32 operand bits
before the instruction discards the low 13 bits. This is a nearest rounding
scheme with a specified tie behavior, not automatically full round-to-nearest-even.

There is additional L3 context: operands reused by multiple MFMAs must be rounded
once, because the adjustment modifies registers in place. The patch builds a
deduplicated schedule and rounds registers ahead of their first use. It also
requires instruction spacing between the VALU write and the consuming MFMA.
Although the comment calls this WAR, that stated producer-to-consumer dependency
is a read-after-write relation; use the actual instruction dependency when
designing a task, rather than reproducing terminology uncritically.

The proposed check measures both numerical error and coherent magnitude bias
via |dot(output,reference)/dot(reference,reference)-1|. A broad elementwise
tolerance alone can miss biased rounding. The task contract must define allowed
precision and ties, and should investigate extreme/special inputs if those are
in scope. Native XF32 requires gfx942 rather than MI250. Confirm the ISA and
generated schedule before treating a software emulation as the same failure.

## Additional retained leads from this reading

- AITER #3556 corrects **test/reference** E8M0 conversion: valid code 134 was
  treated as NaN, while code 255 (NaN) became infinity. This is valuable for
  auditing our future reference implementation, even if later pruning keeps
  kernel faults separate from reference bugs.
- AITER #6724 reports BF16 MoE candidates named reduce that actually use atomic
  scatter into an output only zeroed for atomic mode. The tuner rejects the
  candidates, so the report does not prove a selected production configuration
  failed. Keep the wrapper/kernel mode mismatch and initialization contract.
- rocm-libraries #8309 changes gfx11 WMMA operand banks to avoid serialization.
  The report describes a performance defect, not wrong output. Keep its record
  and classify the eventual oracle accordingly rather than silently discarding it.
- AITER #5418 reports a gfx1250 asynchronous-global-to-LDS compiler hazard with
  a standalone attached reproducer and a bisected AITER revision. It is a
  distinct newer-architecture lead, not evidence of an MI250 failure.

## Collection and review discipline

The first broad-search attempt hit GitHub's limit of five Boolean operators per
query. The collector now splits term groups without dropping terms and partitions
date intervals when a query exceeds GitHub's 1,000-result limit. Public patch
redirects failed DNS resolution in this workspace, so patch collection uses the
GitHub API. Large PRs exceeding the API's 20,000-line diff limit retain paginated
file evidence when available. These are collection limitations, not evidence
against the bugs themselves.

Future technical notes should state which material was read, the original
faulty/fixed revision pair when found, observed versus inferred behavior,
architecture/compiler requirements, triggering dimensions/layouts/lifetimes,
the reference contract, and what remains unverified. A collected record never
automatically becomes a technically reviewed record or a benchmark task.

## AITER #3078: the actual paired-RoPE load-width change

Source: <https://github.com/ROCm/aiter/pull/3078>. Read the complete available
body, discussion, and single-file diff. The body itself ends in an unfinished
code block; that is how it was returned by GitHub.

Unlike #4014, this revision changes `cos_vec` and `sin_vec` from `VEC_SIZE`
elements to `VEC_SIZE/2`. For head size 128 and the kernel's logical width 32,
the last lane starts at cosine 62 and sine 126. Four-element vector loads reach
65 and 129; two-element loads stop at 63 and 127. The arithmetic loop already
consumed only two pairs. The excess reads can therefore be invisible to an
output-only numerical check. The production report is a fused Qwen-Image path
crash; its device ordinal does not identify an architecture.

An extraction must preserve the actual emitted vector loads: unused elements
can be optimized away in a simplified kernel. Inspect the load helper and
assembly at the original revision and place the final row at an inaccessible
boundary. Reading mapped padding without using its values need not change
output, so neither a numerical pass nor unchanged guards proves absence of
the read. Logical width 32 here is a source-level partition, not proof that the
AMD device uses native wave32. This fault occurs in AMD software but vector
over-reading itself is not AMD-exclusive.

## AITER #6598: producer coverage, units, and allocator-dependent NaNs

Source: <https://github.com/ROCm/aiter/pull/6598>. Read full body, discussion,
reviews, and the complete one-file patch.

The hidden intermediate has 640 output columns, of which 576 are unpadded.
Stage 2 consumes the width rounded to its K tile. Stage 1's gate/up row axis
uses two rows per output column, but its grid adds padding measured in columns
to a quantity measured in rows. At tile_n=64, the old interleaved launch has
19 tiles and writes only 608 columns. Stage 2 consumes the unwritten tail.
Stale FP8 values and E8M0 scales can be NaN; multiplication by zero padded
weights does not reliably remove a NaN.

The final patch computes the required written width in output columns, rounds
it up to `tile_k/2`, caps it at the allocated width, and derives the skipped
weight rows with the factor of two. Crucially, the device swizzle now reads
the **actual launch dimensions** (`gpu.grid_dim.x/y`) instead of independently
reconstructing another grid. This is more precise than the earlier body-only
description of making two formulas agree.

Upstream used allocator poisoning with 0xFF, 1/2/4 tokens, 384 experts, top-6,
and the gfx950 tuned FP8 path. The tile_n=128 buckets at 8/16 tokens were
unaffected. For a reduced task, retain the two stages, gate layout, scale
storage, and launch selection. Vary padding and both gate layouts, test bucket
interiors, and inspect intermediate coverage. Zeroing scratch can be a valid
correctness workaround depending on the task contract; do not reject it just
because it differs from the upstream patch. If full producer coverage or
performance is required, state and evaluate that requirement separately.

## CK #3759: sparse values, metadata, and type erasure interact

Source: <https://github.com/ROCm/composable_kernel/pull/3759>. Read the report,
all three implementation-file patches, and the regression's scalar-transform,
int8 end-to-end, and input/layout-generation sections. The remaining packed-int4
test section is available in the evidence and is not claimed fully reviewed.

There are distinct interacting failures, not three different test seeds:

1. A group with one surviving value can duplicate it into an unused compressed
   slot because the old defaults copy input positions 2 and 3. That slot still
   has a live metadata index. `{0,0,0,44}` can contribute 44 twice. Initialize
   unused values to zero. The old unit test actually expected `{V,V}`, showing
   why a unit test can encode the bug rather than the mathematical contract.
2. Packed int4 vectors expose a physical byte scalar type to the transform.
   Scanning groups of four **bytes** violates the logical 2:4 constraint over
   nibbles: all four bytes can be nonzero, overflowing a two-survivor local
   array. The metadata count must also follow logical elements, across both
   compression and fragment extraction. Merely checking the packing trait on
   the erased `int8_t` type does nothing. The fix threads the logical type
   through the transform and adjusts the pipeline's compile-time result type.
3. CK's high-nibble-first layout must be converted into the hardware's raw
   nibble order for values and metadata together. The patch swaps each pair
   of metadata fields and XORs positions with one. Its later explanatory
   comments clarify that this is a **CK layout convention**, not a universal
   RDNA hardware quirk. Earlier comments in the same patch call it a hardware
   quirk; retain this inconsistency rather than propagating it as fact.

The integer reference sums logical dense values in int64. Its generated sparse
input cycles six two-survivor pairs, four single positions, and the zero group,
with varying signs/values. A single canonical mask does not exercise those
contracts. The report also claims a position-2 single-survivor failure, while
some test comments call the canonical pattern safe. Our independent scalar
compression model confirms the position-3 error but does not produce the
position-2 error; resolving the latter requires native instruction metadata
semantics. Test setup uses an explicit gfx1201 target because default
host/device template resolution can disagree and corrupt the host allocation.
The report identifies that as a probe construction mistake, not an additional
library fault.

Native sparse SWMMAC evidence is gfx1201/RDNA4. None of the user's listed
Instinct GPUs supplies that exact target. A software compression/metadata
extraction on MI250 is possible, but must be labeled as such. Verify emitted
intrinsics, full active-wave requirements, and independent raw one-hot mapping
before treating this as an ISA task. No local reproduction was performed.

## rocPRIM #778, rocm-libraries #8263/#11293: align the physical scratch base

Sources: <https://github.com/ROCm/rocPRIM/issues/778>,
<https://github.com/ROCm/rocm-libraries/issues/8263>, and
<https://github.com/ROCm/rocm-libraries/pull/11293>.
Read both complete reports, #11293's body, its implementation/test patches,
and the relevant storage-contract documentation hunk. External attachments
to #778 have not yet been inspected.

#778 reports intermittent exclusive-scan errors on gfx1100 at 1024-element
tile boundaries: misaligned scratch fails 18/200 or 14/200 runs, aligned scratch
0/200. Zeroing scratch does not fix it. #8263 separately reports MI250X/gfx90a
ROCm 7.2.1 failures when the scratch pointer modulo 8 is 4, 5, or 6, including
a complete generated-input reproducer. Passing some other unaligned residues
does not establish those residues as a supported safe contract. The torn
lookback-state explanation is plausible and stated by reporters, but these
reports alone are not an instruction-level proof of the race.

#11293 reserves `alignment-1` extra bytes in the size query and shifts the
physical base to the layout's alignment before assigning subarrays. Aligning
relative offsets alone cannot repair an unaligned base; shifting the base
without reserving padding can exceed the promised allocation. The regression
tries every offset below the maximum type alignment and checks returned typed
pointers. It does not itself rerun the failing scan or prove race elimination.

**Source-location caveat:** the actual changed files are under
`projects/hipccl/hipccl3/rocprim/`, a vendored copy. Do not describe this PR as
proof that the primary rocPRIM package installed on a node contains the fix.
Locate the effective include path and version before reproduction.

For a task, preserve the size-query/execution API, opaque workspace, tile state,
and varying suballocation offsets. Allocate the advertised size with boundaries,
then check pointer alignment, guard integrity, and complete scan output over
repeated launches. A single numerical trial is weak for the reported race;
report fail counts and workload. This is an AMD library portability defect,
with concrete upstream MI250X evidence, rather than a uniquely AMD arithmetic
operation.

## LLVM follow-up to AITER #2011: subtarget gates narrow the hypothesis

Read `GCNSubtarget.h`'s `has12DWordStoreHazard` and `hasVDecCoExecHazard`
definitions and the hazard recognizer's store classification and inline-asm
handling. The first gate is true except for Southern Islands; the second is
`HasGFX940Insts`. The broad older hazard therefore is relevant to gfx90a, while
the SOFFSET-dependent window is gated on a newer instruction family. On the
older path, buffer stores with an SGPR SOFFSET are excluded; flat wide stores
and applicable buffer wide stores require the single-wait-state check.

This strengthens the MI250 candidate rationale, but it still does not establish
which instruction, SOFFSET form, or automatic hazard padding AITER emits.
Inline assembly is only partially visible to the recognizer. Keep compiled
assembly and original compiler version as required evidence for any extraction.

## Triton #12179: wait for the scalar-memory result

Source: <https://github.com/triton-lang/triton/pull/12179>. Read full body and
the one-line patch. `s_memrealtime` writes an SGPR pair through the scalar-memory
path; the gfx9 inline assembly waited on `vmcnt(0)` rather than `lgkmcnt(0)`.
LLVM cannot see the internal dependency and may reuse the apparent completed
output registers. A late timestamp result can then overwrite unrelated state.
The gfx11/gfx12 implementations already use the scalar counter.

This is an especially direct gfx90a candidate, but a timestamp-only test may
miss the corruption. Preserve surrounding live scalar state and vary register
pressure/optimization. Compare both the timestamp behavior and unrelated
computed output, and inspect register allocation. The PR explicitly provides
no new hardware regression because the symptom depends on register allocation.
We have source evidence, not a locally validated stable failure rate. It could
be L2 in a larger instrumented operator; presenting just the incorrect wait
instruction would likely remain L1.

## Triton #12166: assertion reporting crosses a convergence boundary

Source: <https://github.com/triton-lang/triton/pull/12166>. Read body and all
seven patches, including IR checks. The old AMD lowering put print, block
barrier, and trap in the conditionally failing path. Only failing waves reach
that barrier; passing waves reach a later post-assert barrier. Indistinguishable
`s_barrier` instances can pair across these logically different points, so
simply counting barrier instructions cannot establish correct synchronization.

The patch separates reporting and trapping: conditional print, uniform barrier,
conditional trap. Test scalar and tensor predicates, failures confined to some
waves, and operations after the assertion. An expected assertion abort is the
contract here; successful completion is not the oracle. Preserve subprocess
isolation and diagnostics, and distinguish a designed trap from timeout or
illegal memory access. The PR's new evidence is compiler-IR structure, not an
end-to-end hardware comparison in the description.

## Triton #11696: a similar kernel can hide the same LDS race

Source: <https://github.com/triton-lang/triton/issues/11696>. Read full report,
ISA excerpt, and complete reproducer. The gfx942 two-cluster pingpong schedule
places a raw barrier before a partial `lgkmcnt(14)` wait. Another wave group
can overwrite the single LDS tile while reads remain outstanding. With B as
identity and A[r,k]=1000*r+k, erroneous outputs identify A[r,k+64], tracing the
fault to the next K tile rather than random numerical error.

The reported trigger uses 128x128x64 blocks, eight warps, two stages, and the
32x32x2 FP32 MFMA. The generated inductor-like source fails while a tutorial
matmul with matching instruction counts/layouts hides the same hazard by
interleaving pointer arithmetic among LDS reads. Disabling pingpong avoids it;
gfx950 uses another path. A reduction must preserve instruction spacing and
compiler options. Preserve source-identifying inputs as well as random inputs,
inspect generated ISA, and avoid declaring the simplified passing kernel safe.
The report points to `c01b6774b18`; a verified original fix pair remains pending.

## rocm-libraries #13295 and #15521: rendezvous versus read completion

Sources: <https://github.com/ROCm/rocm-libraries/pull/13295> and
<https://github.com/ROCm/rocm-libraries/pull/15521>.
Read both bodies and implementation changes; #13295's complete unit test,
and #15521's test inventory and reported results (not its linked gists).

#13295 adds a barrier before static Stream-K persistent re-entry (modes 1/2/3
and the static branch of 5). The next work item's prologue can reuse LDS while
slower waves finish the previous epilogue. Dynamic paths already synchronize.
Upstream reports about 58/1000 failures on MI350X, none after repair, and a
median performance change of +0.03%. Those are upstream numbers. A task needs
multiple items per workgroup and differing epilogue/prologue durations; one
work item cannot expose persistent reuse. The new generator test checks a
barrier since the last label but does not prove all hardware dependencies.

#15521 is a different missing ordering edge: local reads must **finish before**
the main-loop rendezvous permits another wave's DirectToLds refill. A barrier
alone does not drain those reads. Both placement branches, with and without
ScheduleGROverBarrier, gain a separate local-read wait. Combining it into the
existing `_wait` call is unsafe because that helper drops its vmcnt portion
when asked for both. This helper contract is part of the debugging problem.

The reported race-check sweeps improve 124/2783, 34/300 and 7/8192 failures to
zero, while all solutions pass numerical checks before and after. This is
emulator/race-detector evidence on generated gfx950/gfx942 code, not a hardware
numerical fail/pass or measured gfx950 performance. Do not merge the two PRs
into one counted task without isolating their ordering edges.

## rocm-libraries #14129: preserve a not-yet-isolated production schedule

Source: <https://github.com/ROCm/rocm-libraries/issues/14129>. Read full report;
attached logic/reproducer files remain to be acquired. A generated gfx950
BF16 TN kernel, M1024/N4096/K4096/batch2, fails nondeterministically on MI355X;
a sibling fails on MI350X. Five schedule/layout settings differ from a working
kernel. The reporter explicitly has **not isolated the root cause**. Similarity
to #15521 does not establish that PR as its fix.

The report includes 6/15 wrong launches, two of which passed allclose. Small
integer inputs permit a stronger exact comparison in the stated setup; the
user-kernel API then reports 72/72 wrong launches. Use exact representability
only where accumulation and final conversion actually justify it. Preserve
both aligned and partial N, selected solution identity, library code-object
hash, and the unisolated alternative hypotheses. This is a high-value L3 lead
with missing attribution, not an admitted case.

## rocm-libraries #14819: batch-limit fallback reuses the reduction buffer

Source: <https://github.com/ROCm/rocm-libraries/issues/14819>. Read complete
report and reproducer. Beyond 65535 batches, a GEMV kernel loops over additional
batches inside the same workgroup. A subset of threads reduces shared partials
and writes output; other waves can start writing the next batch's partials
before that reduction ends. A barrier at the end of the iteration addresses
this different reuse boundary. The reporter's standalone gfx942 kernel fails
22/240 calls and 0/240 after the barrier under contention.

Architecture-specific dispatch is essential: tiny gfx90a/gfx942 shapes choose
another clean kernel. gfx942 needed heavy concurrent load; gfx1100/gfx1201
double-complex paths failed idle. The reported corrupted entries never occur
in a workgroup's final iteration, a useful diagnostic signature. Test counts
around the batch limit, multiple subsequent iterations, both generic and complex
overloads, and uniform early-return paths. MI250 is implicated by dispatch
source, but the report does not provide a gfx90a failure measurement. A reduced
loop bound is an adaptation and must preserve multi-wave ownership.

## rocm-libraries #13316: graph capture retains hidden handle-owned state

Source: <https://github.com/ROCm/rocm-libraries/issues/13316>. Read the full
problem/environment/results/contract discussion and the setup/selection part
of its 15 KB reproducer; the remaining implementation is archived.

Two graphs captured sequentially on the same stream with one hipBLASLt handle
have separate public workspace buffers but retain the same handle-owned MBSK
synchronizer address. Concurrent replay then corrupts output on gfx942. Separate
handles avoid it. A per-stream allocation at **capture** time does not separate
two graphs captured on that same stream. The plain concurrent-handle comparison
intentionally violates the documented handle restriction; the graph-replay
contract is the report's unresolved question. Do not score an API violation as
an unambiguous library bug.

The report distinguishes MBSK synchronizer sharing from related Stream-K flag
fixes and explicitly could not obtain an affected gfx90a solution. NaN counts
include unwritten NaN-prefilled output, not only NaNs computed by the kernel.
If extracted, define the supported capture/replay contract, preserve overlapping
execution and allocation lifetime, and verify private state ownership. This is
an L3 runtime/kernel interaction lead whose contract must be settled first.

## Triton #12522: logical barrier arrivals survive physical decomposition

Source: <https://github.com/triton-lang/triton/pull/12522>. Read full body,
descriptor/lowering/header patches, and all new GPU tests and IR-test comments.
An enabled barrier-bearing TDM operation should contribute one arrival per warp.
Redundant warps previously sent no arrival; a gather/scatter lowered into several
instructions could send too many. The former hangs a phase; the latter may
complete it while work remains.

The fix retains the user predicate but gives unused warps a zero-size NOP
descriptor that still arrives. Only the last hardware chunk carries the barrier,
using per-wave ordering to cover prior chunks. Simply lowering the expected
arrival count fails when idle-on-this-operation warps have older work to finish.
Tests separate redundant warps, multiple chunks, and both combined; a small
barrier-bearing B load must also cover an earlier large A load. Repeated phase
parity matters. Scatter tests retain an additional async wait because the
authors have not established that phase completion covers all LDS reads.

This is native CDNA5/gfx1250 functionality in the source and test gates, outside
the user's listed Instinct targets. The workflow excludes some tests in the
emulator for known emulation limitations. Do not claim those exclusions are GPU
passes. Keep as a compiler/IR or future-hardware candidate.

## Triton #12423: retain scheduling regressions as performance leads

Source: <https://github.com/triton-lang/triton/pull/12423>. Read body, scheduler
implementation, and selected control-flow tests; not every test hunk. The change
repairs a performance regression from deferring barriers beyond uses of unrelated
global loads. It moves rendezvous before potential long waits while checking
all affected control-flow paths and grouping candidates that share a barrier.
Source comments correctly call the load-use detection a heuristic, not a precise
hardware outstanding-request model. Reported gfx950 improvements are 29.7% in
one regressed blockscale case and 9.2–12.2% in four A8WFP4 shapes. An accuracy
oracle cannot evaluate this candidate: retain latency/throughput as its eventual
criterion and do not count it as an established wrong-result bug.

## rocPRIM #89/#538/#452: older distinct source mechanisms

- <https://github.com/ROCm/rocPRIM/pull/89>: read body and full single-line fix.
  Keys-only radix sort ends with shared-memory reads; histogram immediately
  reuses the same storage. A barrier at the composition boundary fixes Vega10
  intermittent failures. The report's first paragraph says final write, but its
  linked read/write explanation identifies the actual read-to-reuse dependency.
  Preserve keys-only versus key/value paths and a multi-wave block. This is a
  composition-contract lead, not just a randomly deleted barrier.
- <https://github.com/ROCm/rocPRIM/pull/538>: read body and full patch. Merge
  partitioning has `partitions+1` boundary indices; excess launched threads
  write beyond them even though the repeated endpoint value looks plausible.
  The fix bounds producer IDs and clamps consumer boundary accesses. Test
  partial launch blocks, both inputs' empty/tail cases, and guard writes. Do
  not count grid-padding aliases as separate bugs or attribute generic bounds
  arithmetic exclusively to AMD. No reported hardware type in the body.
- <https://github.com/ROCm/rocPRIM/issues/452>: read full report. gfx1036 is
  misclassified for a DPP broadcast instruction; disabling DPP then exposes a
  missing/default macro problem and template errors. This is compile/dispatch
  evidence. Preserve the target matrix and macro configurations; a native MI250
  run does not exercise the unsupported gfx10 instruction.

## rocWMMA #501: cooperative fragment extent and a dangling transform result

Source: <https://github.com/ROCm/rocWMMA/pull/501>. Read full body and all nine
file patches. The repair spans three contracts: a no-op interleave can forward
a reference to a temporary (now copied before return); an interleaved cooperative
fragment's live register extent is the vector size divided by WaveCount; and
GEMM's local-load layout must be explicitly transformed into the MMA layout,
rather than reinterpreted for free.

The fix passes WaveCount through load/store/fragment transforms, uses the reduced
extent only for cooperative interleaved storage, and adds per-operand transpose
and layout conversion in the test GEMM driver. These changes need separate
ablation before claiming three tasks. Preserve WaveCount=1 and >1, f64 vector
width1 (title's trigger), interleaved/noninterleaved layouts, and A/B orientations.
A round-trip test can hide two inverse wrong transforms; compare a logical
matrix reference through the full load-transform-MMA-store path. No concrete
hardware fail/pass results are given in the short body.

## rocWMMA #42/#48/#95/#150/#517: retain qualifications behind short titles

- #42 (<https://github.com/ROCm/rocWMMA/pull/42>): full diff read. Test GEMM
  schedule used `WaveSpace<TBlockY,TBlockY>` instead of `<TBlockX,TBlockY>`.
  Rectangular workgroups expose what square ones hide. This is test-driver code.
- #48 (<https://github.com/ROCm/rocWMMA/pull/48>): body, file inventory and
  performance hunk read, not the large test reorganization. The named BF16 fix
  changes the MI200 throughput multiplier 512→1024 to stop >100% efficiency
  reporting. Do not interpret the title as a BF16 arithmetic repair.
- #95 (<https://github.com/ROCm/rocWMMA/pull/95>): both patches read. Unsupported
  gfx11 wave shift/rotate/waterfall broadcasts become deprecated identity
  fallbacks and are skipped in those target tests. Successful compilation is
  not proof that a formerly requested broadcast is numerically implemented.
- #150 (<https://github.com/ROCm/rocWMMA/pull/150>): body and DPP/WMMA hunks read;
  other cross-lane driver patches remain unreviewed. Retain missing vector
  returns, recursion formatting and API updates as leads requiring isolation.
- #517 (<https://github.com/ROCm/rocWMMA/pull/517>): body and selected MFMA hunks
  read; large patch not completely reviewed. The OCP float8/bfloat8 gfx950 paths
  gain explicit instruction wrappers instead of inherited FNUZ wrappers. Pin
  intrinsic encoding and compiler behavior before claiming a numerical defect.

## rocm-libraries #14239: scale-product overflow before a finite result

Source: <https://github.com/ROCm/rocm-libraries/pull/14239>. Read full report,
Python scale-helper and GEMM-loop changes; C++ implementation and exhaustive
test patches are archived but not fully reviewed. Two valid E8M0 scales have
an exponent sum in [-254,254], beyond FP32's finite/subnormal range. Forming
their product first can overflow or underflow even when multiplying the dot
product by the combined scale would yield a finite nonzero result. Zero times
an overflowed scale gives NaN. An independent CPU check confirms the report's
2^107 and 2^-119 finite-output examples for 32-element groups.

The repair splits the exponent adjustment around a fused update, with bounds
derived from each target's mantissa format (FNUZ on gfx942, OCP on gfx950).
Special values and signed zeros matter; merely changing multiplication order
is not a proof of its claimed single-rounding contract. The final patch also
folds each group one iteration late to hide scale-load latency, retaining that
group's two scale codes and adding an epilogue fold. Isolate arithmetic repair
from this scheduling change. Test multiple groups with differing signs/scales,
cancellation, subnormals, code255 and real overflow as well as moderate values.
Upstream reports native gfx942/gfx950 GEMM tests and a gfx90a scale-helper probe;
these are distinct workloads. Our CPU witnesses establish the arithmetic
pitfall, not the full GPU or single-rounding claim.

## hipCUB #183 and #16: inline assembly sequencing versus API plumbing

- <https://github.com/ROCm/hipCUB/pull/183>: full body and patch read. A global
  thread load and its wait were two separate volatile assembly statements.
  The compiler inserted a dependent comparison before the wait, causing the
  grid-barrier test to hang on gfx1030. Putting both instructions in one
  assembly statement prevents that interleaving. `volatile` alone does not
  communicate the load's completion latency to the compiler. Preserve polling,
  the scalar/vector data dependency, and emitted ordering when extracting;
  assert progress as well as output. Native MI250 behavior remains unmeasured.
- <https://github.com/ROCm/hipCUB/pull/16>: full patch/body read. InclusiveSum
  and ExclusiveSum forwarded count, operator and initial value in the wrong
  argument order. Retain as an API/template integration record. It supplies no
  AMD-specific ISA mechanism and should not be inflated into a hard GPU race.

## hipBLASLt #1626/#1801/#2066: generator contracts behind complete GEMMs

- <https://github.com/ROCm/hipBLASLt/pull/1626>: both patches read. When the
  packed epilogue processes two FP64 outputs, alpha was applied only to the
  first register pair. The fix multiplies the second pair when `usePK` is set.
  Existing alpha=1 tests hid it; regression adds alpha=2 with beta=0 or2,
  gfx90a/gfx94x. Use different accumulator values and alpha/beta combinations,
  packed/unpacked output widths, and actual generator register offsets. This
  is a plausible bounded L2 MI250 extraction.
- <https://github.com/ROCm/hipBLASLt/pull/1801>: all five patches read. Sparse
  metadata's global-to-local register indices disagree with local-write block
  width; guarded K loads and local writes use different incorrect mappings.
  The patch scales the write index by ceil(blockWidth) and computes guarded
  load metadata indices from loadWidth and bytes-per-element ratio. Test
  configurations add a non-square 8x6 wave tile on gfx94x/gfx950. Native sparse
  instruction support and full/tail K must be retained. This is distinct from
  CK's nibble-compression fault, despite both involving sparse metadata.
- <https://github.com/ROCm/hipBLASLt/pull/2066>: body and implementation patch
  read, test inventory inspected. Low-precision global-to-local loads can
  touch more VGPRs than the generator reserves, particularly with EccHalf or
  relevant WMMA capability settings and small vector widths. The new formula
  scales the actual G2L count by register-bytes/loaded-bytes and applies only
  when the loaded bytes fit below a register. Verify the emitted live register
  range against allocated ranges for A and B, odd wave tiles and FP8/BF8.
  A compilation pass or estimated count alone is not evidence of corruption;
  record the target's capability table and detect aliasing with live neighbors.

## hipBLASLt #1484: division repair needs the complete EXEC-controlled sequence

Source: <https://github.com/ROCm/hipBLASLt/pull/1484>. Read body, full diff and
the complete helper at the PR head. The reported example is floor(13311999 /
2000)=6655, while an approximate reciprocal-based integer divide produces 6656
when remapping a linear workgroup ID into a 3D grid. The patch corrects an
overflowed remainder under EXEC predication, then restores EXEC and reads the
first lane back to SGPRs.

The complete helper resolves an apparent ambiguity in the diff. Its first
`VCmpXEqU32` enables only lanes whose remainder equals the divisor, then
increments their quotient and zeroes their remainder. Lanes with an overflowed
remainder are inactive during that zero, retain it, and enter the later
`VCmpXGtU32` correction after EXEC is restored. This is why the intervening
temporary-zero instruction does not invalidate the intended correction.
Needed evaluation: quotient and
remainder together, divisor boundaries, dividend near 2^24 and 2^32, wave32/64,
and original EXEC/restoration contract. Preserve as a precision/control-flow
lead until emitted-code behavior is established.

## MIOpen #3440/#3867/#3958: dispatch and invocation are part of the fault

- <https://github.com/ROCm/MIOpen/pull/3440>: body and substantive invoker
  changes read. An earlier unconditional output-zeroing change reused its
  `need_set_zero` flag as the BF16 `need_cast` decision. Always clearing output
  does not imply the selected kernel writes an FP32 intermediate. The fix
  restores casting conditions from split-K and, for backward data, geometry
  and dilation. Preserve output type, workspace descriptor, split mode and
  cast kernel together; an all-zero numerical input would conceal a bad cast.
  The body says new tests were still to be added.
- <https://github.com/ROCm/MIOpen/pull/3867>: full body, invoker's direction
  interpretation changes, supporting declarations and selected regressions
  read; the 20-file patch is not fully reviewed. Manual input/output flipping
  made unit-width/height stride adjustment depend on the wrong convolution
  direction. The repair adopts ProblemInterpreter consistently across solvers
  and invokers. A gfx908 workaround preserves original strides because clamping
  them caused faults there. The body describes this as gfx908-specific, while
  the inspected invoker guard is a compile-time workaround macro; trace solver
  applicability before assuming runtime target gating. Regression tolerances
  are raised on some paths; their numerical meaning requires the test helper,
  not copying the literal values into our evaluator.
- <https://github.com/ROCm/MIOpen/pull/3958>: full body and both patches read.
  The naive convolution passes global work size, not just workgroup count, to
  a uint32 launch API. N32768/K1024 times block256 equals2^33 and truncates to0.
  The gfx950 ViT patch-embedding report ties a later unrelated launch failure
  to this earlier invalid launch. Fix both solver eligibility and invocation
  geometry validation, allowing Find to try another solver. Check the API
  boundary at2^32, NCHW/NHWC formulas and post-failure context behavior. Widening
  only the intermediate multiplication cannot enlarge a uint32 API parameter.

## rocBLAS #1346: mixed-architecture process state is an unresolved lead

Source: <https://github.com/ROCm/rocBLAS/issues/1346>. Read the main report,
architecture-error log excerpts and reversed device-order experiment. The
attachment and every repeated long kernel name were not inspected. Sequential
GEMMs on gfx906 and gfx1030 pass initially, then the first-used device fails;
reversing the device order reverses which one fails. Logs show a gfx1030 code
object being considered for gfx906. That supports investigating cache/module
ownership by device/architecture; it does not isolate whether Tensile, rocBLAS
or HIP is responsible. Need a fixed revision and explicit API return-code
checks before a task. Different architectures must be visible within one
process to preserve this trigger; separate remote GPU runs do not reproduce it.
