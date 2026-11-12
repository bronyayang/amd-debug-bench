# From upstream evidence to harder debug tasks

These are mechanisms traced in this research pass, not newly admitted tasks or
a pruned selection. The complete unpruned indexes remain beside this file.
L2/L3 labels below are design hypotheses: model runs must measure difficulty.
An instruction shown in isolation can be easy even when its production failure
was difficult to diagnose.

| Mechanism and source | Context worth preserving | What a weak evaluation misses | Hardware relationship |
|---|---|---|---|
| Atomic split-K ownership, AITER #7637 | Wrapper split planner, kernel pointer origin, mask and atomic reduction (L2/L3) | Global endpoint masking does not prevent interior overlap | Upstream gfx90a run used transplanted tuning configs |
| Scratch alignment, rocPRIM #778 / rocm-libraries #8263/#11293 | Size query, suballocation, typed scratch, lookback state (L3) | Pointer-only repair overruns the promised allocation; one scan trial misses a race | Reported on MI250X and gfx1100; fix location is vendored |
| Timestamp completion, Triton #12179 | Instrumented operator with live SGPRs around inline asm (L2) | Monotonic timestamps alone miss corruption of reused scalar registers | Native gfx9 candidate; needs register-allocation-sensitive reproduction |
| FP64 alpha, hipBLASLt #1626 | Packed epilogue and register indexing (L2) | alpha=1 hides the unscaled second result | Regression includes gfx90a/gfx94x |
| Cooperative fragment layout, rocWMMA #501 | Cooperative load, local fragment extent, transpose, MMA and store (L3) | Round trips can conceal matching wrong transforms | f64 and wave-count candidate; original device result not provided |
| Inline load/wait, hipCUB #183 | Polling grid barrier and compiler scheduling (L2/L3) | Two volatile asm statements still permit early dependent use | Reported gfx1030; gfx90a needs verification |
| Sort-to-histogram scratch reuse, rocPRIM #89 | Keys-only block primitive composed with another user of shared storage (L2) | A standalone sort test never exercises the reuse boundary | Reported Vega10; generic multi-wave extraction possible |
| Division and EXEC, hipBLASLt #1484 | Reciprocal estimate, correction masks, SGPR readback and grid mapping (L3) | Small dividends and quotient-only checks miss remainder/correction errors | AMD instruction sequence; wave32/64 contract needs testing |
| BF16 casting, MIOpen #3440 | Kernel selection, workspace type, zeroing and final cast (L2/L3) | Zeroing and casting are different decisions; zeros conceal bad interpretation | AMD solver integration, not an exclusive ISA rule |
| Direction-dependent stride, MIOpen #3867 | Forward/backward/weight-gradient parameter interpretation (L3) | Ordinary H/W hide unit-dimension cases; tolerance changes can hide errors | gfx90a regressions and gfx908-specific workaround |
| Launch narrowing, MIOpen #3958 | Solver applicability, uint32 launch boundary, fallback and next operation (L3) | Wide host arithmetic still narrows at the API call | Reported MI355X; host/API extraction possible elsewhere |
| MoE producer coverage, AITER #6598 | Gate/up layout, FP8 values/scales, padding, two stages and dispatch (L3) | Zero weights do not remove NaNs in unread/unwritten intermediates | Original gfx950 path; MI250 extraction is an adaptation |
| XCD permutation, AITER #4315/#7567 | Grid remapping, bucket selection, routing and atomic second stage (L3) | Divisible grids or empty routed tiles conceal duplication and omissions | XCD tuning origin; MI250 arithmetic version is an adaptation |
| BF16 atomic bounds, rocm-libraries #12594 | Buffer view and global packed-atomic fallback (L2/L3) | Zero atomic adds can fault without numerical errors; vector-wide rejection drops valid pairs | Exact path gfx942, available on MI300X/MI325X |
| LDS completion before rendezvous, Triton #11696 | Two-cluster pingpong, instruction spacing and MFMA operand layout (L3) | A simpler kernel can contain the same hazard but never fail | Reported gfx942; gfx950 takes a different path |
| Persistent re-entry, rocm-libraries #13295 | Multiple work items per workgroup and epilogue/prologue LDS lifetime (L3) | One item per workgroup cannot exercise reuse | Upstream MI350X numerical evidence |
| DirectToLds read completion, rocm-libraries #15521 | Local-read wait, cross-wave barrier, refill and generator wait helper (L3) | Numerical tests pass despite reported race-detector failures | gfx942/gfx950 generated-code evidence; no reported gfx950 timing |
| GEMV batch-loop reuse, rocm-libraries #14819 | Batch-limit fallback, shared reduction, scalar/complex overloads (L3) | Small batches and clean alternate dispatch hide the race | gfx1100/gfx1201/gfx942 measured; gfx90a dispatch implicated only |
| XF32 rounding, rocm-libraries #9176 | Native MFMA, rounding once per reused register, schedule (L3) | Broad tolerance misses coherent bias; double rounding reused values is wrong | Native gfx942 path |
| MX scale range, rocm-libraries #14239 | Format-specific exponent bounds, group accumulation and delayed epilogue (L3) | Product of valid scales overflows before a finite result; moderate inputs miss it | Native GEMM gfx942/gfx950; upstream scale-helper probe gfx90a |
| Sparse compression, CK #3759 | Logical/physical type, values, metadata and wave layout (L3) | Fixed sparsity masks and transform-derived references encode the bug | Native gfx1201 is outside the listed Instinct devices |
| Sparse metadata registers, hipBLASLt #1801 | Guarded loads, local-write width and register mapping (L3) | Full-K square tiles miss tail/layout disagreement | Native sparse paths gfx94x/gfx950 |
| G2L register reservation, hipBLASLt #2066 | Capability table, packed load width, register allocator and live neighbors (L3) | Counting bytes alone can underestimate touched register slots | Architecture/capability-dependent; needs emitted-code checks |
| Captured graph state, rocm-libraries #13316 | Graph lifetime, hidden synchronizer, separate workspaces and concurrent replay (L3) | Per-stream state at capture does not separate graphs captured on one stream | gfx942 evidence; API contract remains disputed |
| TDM arrival accounting, Triton #12522 | Redundant warps, multiple chunks, earlier transfers and phase parity (L3) | Adjusting the expected count can abandon earlier work | Native gfx1250/CDNA5 is outside listed devices |

Full source links, read scope, uncertainties and other retained leads—including
performance-only and test/reference problems—are in [DEEP_REVIEW.md](DEEP_REVIEW.md)
and [review-ledger.json](review-ledger.json).

## What the author must establish before packaging

The benchmark author needs a stronger explanation than the information supplied
to the repair model. Trace the original faulty and fixed revisions, the caller
contract, the precise trigger, and why the fix removes it. Keep reported,
inferred and locally measured behavior separate. A PR's merged state is not a
proof that its final comparison exposes the original fault; AITER #5480 is a
concrete counterexample.

Preserve the interaction that made the bug real. For example, test complete
split ownership rather than a single K mask, actual routed MoE tiles rather
than an arbitrary swizzle array, and live registers around inline assembly
rather than a timestamp returned immediately to the host. Avoid increasing
file length merely to make a task look hard.

Use an independent mathematical reference and test the failure's real effect.
Numerical differences, illegal accesses, nontermination, expected assertion
traps, compile rejection and performance regressions need different outcomes.
The CPU witnesses in [author-checks.json](author-checks.json) demonstrate six
evaluation pitfalls; they do not validate GPU tasks.

Try plausible partial repairs against additional conditions: pointer alignment
without allocation headroom, whole-vector bounds checks, only the global K tail,
only one schedule branch, repeated rounding, or an altered barrier count. Accept
alternative repairs when they satisfy the stated contract. A scratch clear or
slower fallback should not fail merely because it differs from the original
patch; any performance requirement must be explicit and measured.

Freeze runtime/compiler versions and preserve the emitted code when that code
determines the trigger. Vary non-square layouts, interior tuning buckets, partial
tiles, suballocation offsets and repeated iterations according to the source
mechanism. Repeated launches measure intermittent failure; repeated random seeds
do not create additional independent bugs.

This source archive contains answers and belongs to benchmark development.
The current harness does not export it to repair agents. When building PR-derived
tasks, state the source/Internet access condition and group related upstream
fixes when separating task families. A public patch may be familiar to a model;
successful repair is not by itself proof of novel causal discovery.
