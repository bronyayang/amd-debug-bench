# Expanded candidates for Levels 2 and 3

**31 source-backed candidates: 13 proposed Level 2 and 18 proposed Level 3.**
This expands the original six-candidate shortlist by 25. The runnable benchmark
still contains **48 Level 1 tasks**; no Level 2/3 GPU task was added by this research.

Reviewed 64 PR records in total, including 44 additional records after the
initial investigation. The expansion used 20 additional GitHub searches plus
follow-up PR reads. Titles and descriptions were checked against final patches;
the selected candidates are only a subset of the reviewed PRs.

All IDs below are research IDs. Tiers describe intended reasoning requirements,
not measured model difficulty. A one-line repair can require tracing a complete
operator; a large patch is not automatically hard.

## Practical implementation order

Start with the single-GPU candidates that have concrete numerical triggers:
L2-01/02/04/06/08/09/10 and L3-08/10/11/12/17/18. These cover attention,
quantization, grouped GEMM, reductions, top-k, and routing without requiring
graph capture or multi-device execution. They are still candidate extractions,
not promises of successful MI250 reproduction.

Next add real large-address buffer cases and cooperative fragment transforms.
Give races, rare stale reads, allocator lifetime, and graph replay separate
reproduction budgets. L3-16 needs multiple GPUs and is a later extension.

A useful target is **at least 12 validated tasks per harder tier**, giving 72
total with the existing 48. This is a target, not the current corpus size.
The 31-row pool provides alternatives if extraction fails, but the L2 reserve
margin is small; retain rejected attempts and continue targeted discovery as needed.

## Proposed Level 2: complete operator repair

| ID | Candidate and upstream fix | Trigger / context to retain | MI250 route; effort |
|---|---|---|---|
| L2-01 | **Fused attention mask uses the output descriptor** — [CK #3564](https://github.com/ROCm/composable_kernel/pull/3564) | Rectangular score and output shapes whose softmax extent differs from the final output width. | HIP extraction; medium |
| L2-02 | **Fully bias-masked online softmax rows** — [CK #3326](https://github.com/ROCm/composable_kernel/pull/3326) | Entire rows set to negative infinity through bias, including a mode without an explicit mask. | HIP extraction; medium |
| L2-03 | **Wave scan and reduction memory ordering** — [rocPRIM #348](https://github.com/ROCm/rocPRIM/pull/348) | Shared-memory scan/reduction with different subgroup widths and repeated overwrite phases. | HIP extraction; high |
| L2-04 | **Quantization vector tails contaminate the scale** — [AITER #6677](https://github.com/ROCm/aiter/pull/6677) | Odd BF16/FP16 input width, including width 3 with a large value immediately after the logical input, and incomplete output vectors. | HIP extraction with supported quantized type; medium |
| L2-05 | **RMSNorm rounds once too often** — [CK #3681](https://github.com/ROCm/composable_kernel/pull/3681) | Inputs and gamma near BF16 rounding boundaries that distinguish the intermediate conversion after gamma multiplication. | HIP extraction; medium |
| L2-06 | **Grouped GEMM main-loop length uses the wrong units** — [CK #3466](https://github.com/ROCm/composable_kernel/pull/3466) | K0/K1 tile shapes near the main-loop threshold; groups with compatible and incompatible main-loop requirements. | HIP extraction; medium |
| L2-07 | **Fused RMSNorm quantization bounds packed FP4 as bytes** — [AITER #4467](https://github.com/ROCm/aiter/pull/4467) | Ragged logical output rows whose packed byte size differs from the rounded logical element count; guard the following row. | Packed-integer HIP adaptation; medium |
| L2-08 | **Transpose and packing ignore actual tensor strides** — [AITER #1631](https://github.com/ROCm/aiter/pull/1631) | Equal logical tensors presented as contiguous, transposed, and padded-stride views. | HIP extraction; medium |
| L2-09 | **mHC squared-accumulator reduction reads padded splits** — [AITER #3278](https://github.com/ROCm/aiter/pull/3278) | ACTUAL_KSPLIT smaller than its power-of-two padded launch extent, with partial output rows. | HIP extraction; medium |
| L2-10 | **DPP block reduction consumes invalid lane values** — [rocPRIM #660](https://github.com/ROCm/rocPRIM/pull/660) | One- and multi-wave blocks plus sub-wave logical reductions; vary the number of partials in the last reduction. | HIP extraction; medium |
| L2-11 | **GEMM epilogue leaves per-row scales unbounded** — [AITER #4546](https://github.com/ROCm/aiter/pull/4546) | M not divisible by the tile size while N remains an exact multiple; the last tile loads per-row scales outside M. | HIP buffer-descriptor adaptation; medium |
| L2-12 | **Blockscale GEMM wrapper misidentifies scale layout** — [AITER #4406](https://github.com/ROCm/aiter/pull/4406) | Flattened-transpose versus strided-transpose scales through both fallback and selected backend routes. | HIP extraction with supported arithmetic; medium |
| L2-13 | **MoE sorting frees its workspace before launch** — [AITER #2381](https://github.com/ROCm/aiter/pull/2381) | Sorting sizes that allocate temporary workspace, with allocator reuse/poisoning between scope exit and consumer use. | HIP wrapper/allocator extraction; high |

## Proposed Level 3: interaction repair

| ID | Candidate and upstream fix | Trigger / context to retain | MI250 route; effort |
|---|---|---|---|
| L3-01 | **Strided attention view selects an unsafe buffer path** — [AITER #6661](https://github.com/ROCm/aiter/pull/6661) | Same logical element count but different physical strides, crossing the descriptor/offset boundary near 2 GiB. | Large-address HIP adaptation; high |
| L3-02 | **Cooperative fragment transform loses the wave count** — [rocWMMA #501](https://github.com/ROCm/rocWMMA/pull/501) | One versus several cooperating waves and different fragment layout transformations. | rocWMMA/HIP extraction; high |
| L3-03 | **Softmax reductions reuse LDS before readers finish** — [CK #323](https://github.com/ROCm/composable_kernel/pull/323) | Repeated maximum/sum reduction rounds over multiple waves and enough concurrent blocks to vary timing. | HIP extraction; high |
| L3-04 | **Deterministic attention backward narrows accumulation strides** — [CK #3615](https://github.com/ROCm/composable_kernel/pull/3615) | dq_acc shapes/strides whose address arithmetic exceeds signed int32 range. | Large-address HIP extraction; high |
| L3-05 | **Split-K convolution pointer rebasing disagrees with descriptors** — [CK #3169](https://github.com/ROCm/composable_kernel/pull/3169) | Grouped convolution backward-weight tensors above 2 GiB and multiple split-K partitions. | Large-address HIP extraction; high |
| L3-06 | **Padded query programs overwrite another split result** — [AITER #7472](https://github.com/ROCm/aiter/pull/7472) | Padded query rows mapping to statistics slots owned by another program, then merging those statistics. | HIP extraction; high |
| L3-07 | **Uneven split-K GEMM breaks producer and reducer agreement** — [AITER #6854](https://github.com/ROCm/aiter/pull/6854) | Uneven K partitions such as K=1792, with split counts and tile sizes that leave a short last partition. | HIP extraction with supported arithmetic; high |
| L3-08 | **Dropped MoE routes become invalid LDS and scatter indices** — [AITER #7365](https://github.com/ROCm/aiter/pull/7365) | Routes containing expert -1 or expert >= E mixed with valid routes. | Integer HIP adaptation; medium |
| L3-09 | **Stream-K flags misalign the partial-result workspace** — [CK #3625](https://github.com/ROCm/composable_kernel/pull/3625) | Flag counts whose byte size is not a multiple of 128, varying Stream-K partitions and repeated execution. | HIP/CK extraction with stress runs; high |
| L3-10 | **Segmented top-k reuses stale bins on its last radix pass** — [rocm-libraries #14673](https://github.com/ROCm/rocm-libraries/pull/14673) | 8-bit keys with radix_bits=7: a 128-bin first pass followed by a two-bin final pass. | HIP/rocPRIM extraction; medium |
| L3-11 | **Attention backward reuses O strides for dO** — [AITER #2808](https://github.com/ROCm/aiter/pull/2808) | O and dO with equal shapes but different strides, including a non-contiguous dO. | HIP extraction; medium |
| L3-12 | **Paged attention reconstructs the wrong KV block pitch** — [AITER #3498](https://github.com/ROCm/aiter/pull/3498) | Interleaved K/V storage where the real block stride is twice the reconstructed contiguous pitch. | HIP extraction; medium |
| L3-13 | **Large output strides silently drop attention logits** — [AITER #4244](https://github.com/ROCm/aiter/pull/4244) | Sparse-MQA logits with row offsets near/above 2 GiB, prefilled output markers, and a downstream index consumer. | Large-address HIP adaptation; high |
| L3-14 | **KV quantization reuses reduction scratch too early** — [AITER #5576](https://github.com/ROCm/aiter/pull/5576) | Consecutive K/V amax reductions in the same instantiation with multi-wave, high-occupancy launches. | HIP extraction with supported quantized type; high |
| L3-15 | **Captured split-K launches reuse dirty semaphores** — [AITER #4916](https://github.com/ROCm/aiter/pull/4916) | Dirty counters before capture, repeated graph replay, and multiple captured launches needing distinct slots. | HIP graph plus source-consumer adaptation; high |
| L3-16 | **Two-stage allreduce publishes peer data with relaxed flags** — [AITER #2890](https://github.com/ROCm/aiter/pull/2890) | Repeated fused allreduce/RMSNorm calls; report describes TP8 and per-rank volume above roughly 1.2 MB. | Multiple MI250 devices; later extension; high |
| L3-17 | **Empty attention splits leave unreadable merge scratch** — [AITER #3641](https://github.com/ROCm/aiter/pull/3641) | Sequence length smaller than NUM_KV_SPLITS and scratch prefilled with adversarial values. | HIP extraction; medium |
| L3-18 | **MoE sorting leaves stale reverse routes for scatter** — [AITER #6467](https://github.com/ROCm/aiter/pull/6467) | Duplicate expert routes with zero-weight slots, reused reverse-index storage, and changed routing across calls. | Integer HIP extraction; medium |

## What the count means

- 31 is a candidate count, not a count of reproduced faults, independent root causes, or successful model repairs.
- The source pool includes HIP, CK, rocPRIM, rocWMMA, Triton/Gluon, FlyDSL, and host wrappers. A HIP extraction is a new source-derived task, not an exact replay of a different architecture or compiler.
- Direct AMD content includes DPP and wave participation, cooperative fragments, buffer descriptors/ranges, and LDS or peer-memory ordering. Shape, stride, rounding, and sentinel bugs in AMD libraries are not AMD-exclusive.
- Related operator instances remain labeled: L3-01/13 share address-range ideas; L3-03/14 share scratch-lifetime ideas. AITER #4673 and rocPRIM #245 stay alternatives rather than increasing the count.
- L3-15 has a source-available wrapper fix but an ASM production consumer. A bounded HIP consumer would be an explicit adaptation. L3-16 is a multi-GPU extension.
- The full operator, wrapper, or producer/consumer context listed in the catalog must survive extraction. Otherwise the intended L2/L3 label is not justified.

## Harness work tied to these candidates

The current single int32 kernel interface needs float/packed outputs, strided
inputs, multiple outputs, and a small editable operator wrapper first. Add
multiple files/intermediate stages for routing and backward attention. Large
allocations, repeated race trials, allocator controls, graph replay, and peer
memory are later capabilities, each driven by a concrete case.

The evaluator/reference remain outside editable files. Preserve visible compiler
and GPU feedback, then evaluate additional shapes/strides/routes with the same
repair budget. Report model success, attempts/tokens, and repaired runtime.
For races and hangs, report failures per launch and timeout outcomes separately.
No LLM experiments were run for this expansion.

## Alternatives and rejected interpretations

These records are **not included in the 31**. The full pinned record and file
hashes are in [catalog.json](catalog.json). Some are promising later work;
others were rejected because the inspected evidence does not establish a task.

| Source | Disposition | Reason |
|---|---|---|
| [AITER #252](https://github.com/ROCm/aiter/pull/252) | needs investigation | Wrapper widens moe_buf.nbytes and updates CK submodule/compiler flags together. Underlying CK changes and large-token trigger must be isolated. |
| [AITER #2011](https://github.com/ROCm/aiter/pull/2011) | needs investigation | Residual-out accuracy title does not identify a rounding fault. Final patch changes template/interleave store helpers and dispatch; root cause not established. |
| [AITER #2877](https://github.com/ROCm/aiter/pull/2877) | needs investigation | Broad split-K stabilization includes state changes, split-count limits, and disabled paths. Prefer the bounded graph-state candidate #4916; isolate a single regression before adding another. |
| [AITER #4014](https://github.com/ROCm/aiter/pull/4014) | needs investigation | Final diff shrinks cos/sin local vector types, but the old scalar load loop already reads VEC_SIZE/2 entries. Claimed over-read needs full-source/compiler evidence; title alone is insufficient. |
| [AITER #4346](https://github.com/ROCm/aiter/pull/4346) | related alternative | Missing end_sync in fused allreduce/RMSNorm. Related multi-GPU alternative to #2890; do not count both as independent mechanisms. |
| [AITER #4438](https://github.com/ROCm/aiter/pull/4438) | compile track | dim=1024 with 16 items times wave32 covers only 512 values and fails JIT constraints; fixed vector size 32. Compile-only gfx1250 case, not an MI250 runtime fault. |
| [AITER #4506](https://github.com/ROCm/aiter/pull/4506) | needs investigation | Body says view-to-transpose correction, but final patch retains view as default and adds is_x_scale_strided. Need precise consumer ABI; #4406 is the clearer selected stride-contract source. |
| [AITER #4673](https://github.com/ROCm/aiter/pull/4673) | related alternative | Detailed strided-cache span and descriptor-boundary regression; closely overlaps selected #6661. Retain as an alternate source/test design, not another task count. |
| [AITER #5480](https://github.com/ROCm/aiter/pull/5480) | needs investigation | Description claims to fix group_size=32 in (4096,6144], but the final old code already selects 16/8 for every nonzero group size. The diff instead lets multiples of 24 retain the 24-item path. Need the actual buggy parent/reproducer; do not count the claimed regression. |
| [AITER #6481](https://github.com/ROCm/aiter/pull/6481) | binary only inspiration | MLA page products and address updates need full-width unsigned arithmetic and carry propagation across 4 GiB. gfx950/gfx942 binary updates only; do not advertise as source-replay tasks. |
| [AITER #6528](https://github.com/ROCm/aiter/pull/6528) | binary only inspiration | Rounded page count is not the number of complete tiles; lengths 241-255 must enter the masked tail path. gfx950 binary updates only; a synthetic HIP tail case is an adaptation, not this original regression. |
| [AITER #6736](https://github.com/ROCm/aiter/pull/6736) | reserve | FP8 stage2 tile eligibility must respect gfx950 MFMA K granularity, intermediate dimensions, and shuffled-weight layout. Requires gfx950 for the original FP8 path; MI250 does not implement that instruction path. |
| [AITER #7016](https://github.com/ROCm/aiter/pull/7016) | reserve | Typed E8M0 scale storage must be reinterpreted as bytes in gfx1250 MoE routing. Exact hardware path unavailable on the listed MI2xx/MI3xx GPUs; a byte-storage adaptation may be too easy. |
| [AITER #7147](https://github.com/ROCm/aiter/pull/7147) | reserve | Concrete alignment guards for offset attention scratch and odd output strides; gfx1250 path. Claimed numerical scaling changes in the body are absent from this final diff. Reserve the alignment mechanism only. |
| [AITER #7540](https://github.com/ROCm/aiter/pull/7540) | compile track | Wave32 gfx1250 cannot use GFX9 DPP row broadcasts. Exact symptom is compilation/architecture porting, not a MI250 numerical fault. |
| [AITER #7574](https://github.com/ROCm/aiter/pull/7574) | binary only inspiration | Output re-layout reuses LDS that other waves may still read as V; production failure can depend on inter-wave skew. PR publishes 16 code objects, not the edited kernel source; use as mechanism evidence, not a directly reversible source task. |
| [AITER #7804](https://github.com/ROCm/aiter/pull/7804) | reserve | Attention A2A MX scale producer backing must include zeroed 256-row slack expected by consumer. Multi-GPU gfx950 integration and buffer-capacity contract; later hardware extension. |
| [CK #34](https://github.com/ROCm/composable_kernel/pull/34) | needs investigation | Historical reduction import/rework spans wrappers and utilities; no isolated fault selected from this broad change. |
| [CK #2656](https://github.com/ROCm/composable_kernel/pull/2656) | needs investigation | Broad generic-reduction changes without a sufficiently established failing trigger/root cause. |
| [CK #3611](https://github.com/ROCm/composable_kernel/pull/3611) | needs investigation | Large pipeline refactor adds prefetch and interwave variants; no isolated failing input or single regression established from the reviewed material. |
| [CK #3666](https://github.com/ROCm/composable_kernel/pull/3666) | excluded | Changes scale initialization in examples/tests, not a demonstrated kernel defect. |
| [CK #3778](https://github.com/ROCm/composable_kernel/pull/3778) | excluded | Performance optimization folds scale into exp2 and preserves LSE domain; not a bug-fix regression. Could inspire a synthetic task but cannot be claimed as an observed bug. |
| [rocPRIM #245](https://github.com/ROCm/rocPRIM/pull/245) | related alternative | Blocked-to-striped exchange needs a wave memory-ordering point. Originally reported on Navi; do not assume removing the barrier fails on MI250 or count it as independent of #348. |
| [rocPRIM #491](https://github.com/ROCm/rocPRIM/pull/491) | not selected | PR discusses MI300 cache-bypassing lookback synchronization and performance, plus API restoration. The inspected description does not establish a standalone wrong-result bug; do not count this as a confirmed correctness case. |
| [rocm-libraries #12829](https://github.com/ROCm/rocm-libraries/pull/12829) | reserve | Grouped BQuant INT4 requires agreement between warp tiles, scale encoding, and packed weight permutation on gfx942/gfx950. Useful L3 later-hardware candidate; exact instruction paths unavailable on MI250. |
| [rocm-libraries #13251](https://github.com/ROCm/rocm-libraries/pull/13251) | reserve dispatch track | A fallback launch path drops runtime wave-size information, producing mismatched host/device kernel instantiations. Launch/configuration repair rather than numerical kernel repair; the current single-file kernel-only harness cannot score the exact fix. |
| [rocm-libraries #14183](https://github.com/ROCm/rocm-libraries/pull/14183) | reserve | gfx1250 TDM epilogue rejects split-K; separate missing wait before LDS reuse is described as latent/uninstantiated. Do not count that latent issue as observed GPU failure. |
| [rocm-libraries #14302](https://github.com/ROCm/rocm-libraries/pull/14302) | compile track | gfx90a INT8 MFMA accumulator vector types need bit_cast under stricter compiler checks; generated machine code unchanged. This is a compile failure, not incorrect accumulation. |
| [rocm-libraries #15011](https://github.com/ROCm/rocm-libraries/pull/15011) | reserve | WMMA C-to-A conversion has OOB loop bounds and strict-aliasing UB exposed by compiler changes. Report is gfx1151/RDNA; requires a different hardware/compiler track. |
| [triton-lang/triton #10194](https://github.com/triton-lang/triton/pull/10194) | reserve | Wait counts computed before BlockPingpong reordering are invalid after def-use distances change. Exact example targets gfx950 async operations; requires a compiler pass task or an architecture-matched kernel. Not a drop-in MI250 HIP task. |
| [triton-lang/triton #11566](https://github.com/triton-lang/triton/pull/11566) | reserve | Transitive overlap between register bases makes additive/XOR address partitioning invalid. Original reports are RDNA3/3.5. A HIP layout adaptation must be labeled derived; a compiler repair needs a separate build environment. |
| [triton-lang/triton #11765](https://github.com/triton-lang/triton/pull/11765) | reserve | A bare s_barrier can let another warp group overwrite LDS while local reads remain outstanding. A source-available compiler scheduling fix; a reduced MI250 implementation needs a demonstrated equivalent instruction path. |
| [triton-lang/triton #11904](https://github.com/triton-lang/triton/pull/11904) | reserve compiler track | A float64 buffer atomic exchange must move bits through a same-width integer intrinsic. Original AMD validation was compile-only for gfx942/gfx950/gfx1250, not hardware execution. Separate compiler failure from kernel wrong output. |

## Evidence and next extraction record

[catalog.json](catalog.json) records the proposed trigger, context to retain,
AMD relevance, MI250 adaptation, effort, harness needs, qualifications, PR
head/merge SHAs, file blob SHAs, and hashes of the GitHub text patches.
All PR file lists were checked against changed_files. A hash of an available
text hunk does not establish that GitHub supplied the entire source file.

Before calling a candidate a benchmark task, pin its actual faulty/fixed source
pair, execute both on the target GPU, record any adaptation, and verify that
the extracted operator still exposes the intended failure. Merely reverting
a PR or running an arithmetic probe does not establish those facts.

The [initial investigation](../amd-prs-20261111/README.md) remains unchanged
as a historical record of the first six candidates and three CPU probes.
