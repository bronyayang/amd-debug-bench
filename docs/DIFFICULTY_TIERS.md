# Three difficulty tiers

The existing 48 tasks form **Level 1: isolated mechanism repairs**. The first
three-task model pilot was easy for most models; it did not establish that all
48 tasks are equally easy. Keep its results and definitions unchanged.

The current runnable benchmark has **48 L1, 2 proposed L2, and 4 proposed L3
tasks: 54 total**. The six [operator tasks](../operators/README.md) are validated
on MI250; their model difficulty remains unmeasured.

The earlier [expanded PR catalog](../research/amd-prs-expanded-20261111/README.md)
contains **31 candidate designs: 13 proposed L2 and 18 proposed L3**, selected
from 64 reviewed PR records. This includes the original six candidates below.
That research snapshot has been preserved. Its 31 designs have not yet been
implemented as benchmark tasks. The six delivered operator tasks use different
source records from the later research; they are not completion of the older
31-candidate queue. Related mechanisms may still overlap.

| Level | Runnable and GPU-validated | Earlier candidate designs still pending | Implementation target |
|---|---:|---:|---:|
| L1 | 48 | — | 48 |
| L2 (proposed) | 2 | 13 | At least 12 |
| L3 (proposed) | 4 | 18 | At least 12 |

The implementation target remains at least 72 total tasks. Reaching it requires
**10 additional L2 and 8 additional L3 tasks** beyond the first delivery.
Candidate counts are not runnable task counts or guarantees of independent
fault families. The first six-task delivery is an intermediate checkpoint.

| Level | What the model must do | Example |
|---|---|---|
| 1 — Local repair | Correct an isolated AMD semantic mistake in a short kernel. | A 64-lane ballot was stored in a 32-bit value. |
| 2 — Operator repair | Find a fault inside a complete operator, tracing its helpers, dimensions, and intermediate values. | A fused attention operator constructs its softmax mask from the wrong tensor descriptor. |
| 3 — Interaction repair | Find the assumption that fails between layout and addressing, cooperating waves, or successive pipeline stages. The relevant context must be included in the task. | A strided KV view fits the element-count check but exceeds the buffer-offset range; or a later stage overwrites LDS before earlier reads finish. |

Level 3 does **not** require two injected bugs. A single missing synchronization
point or a single incorrect dispatch condition can be difficult to diagnose.
The number of changed lines is not a useful difficulty measure.

## Expanded extraction queue

The [full candidate tables](../research/amd-prs-expanded-20261111/README.md)
add quantization tails, grouped-GEMM loop units, packed-output bounds, DPP
reductions, scale descriptors, uneven split-K, MoE route metadata, segmented
top-k state, backward-attention strides, and empty attention splits.

Start with the single-GPU operator and multi-stage numerical cases. Large-address
loads/stores and cooperative fragments follow. Rare races, allocator lifetime,
graph replay, and multi-GPU synchronization need separate reproduction effort.
The catalog distinguishes direct AMD semantics from general bugs in AMD libraries,
and exact upstream paths from proposed HIP adaptations for MI250.

A useful target is at least 12 validated tasks per harder tier: 72 total with the
existing 48. The current candidate pool supports working toward that target,
with further discovery if candidates fail extraction. It is not a claim that
72 tasks exist or that every candidate will be difficult for models.

## Original six extraction candidates

These are six source-derived candidates, not six ready benchmark cases. Start
with the source-available fixes below, reproduce each mechanism, then decide
whether the reduced task preserves its difficulty.

| Proposed level | Source | Preserve in the task | Inputs that matter |
|---|---|---|---|
| 2 | [CK #3564](https://github.com/ROCm/composable_kernel/pull/3564) | Fused GEMM–softmax–GEMM and descriptor construction; the final output width is not the softmax extent. | Rectangular score/output shapes as well as square shapes. |
| 2 | [CK #3326](https://github.com/ROCm/composable_kernel/pull/3326) | Bias masking, online softmax state, normalization, and log-sum-exp output. | Entire rows suppressed by `-inf` bias, including a configuration without an explicit mask mode. |
| 2 | [rocPRIM #348](https://github.com/ROCm/rocPRIM/pull/348) | A complete shared-memory scan/reduction, including the read and overwrite phases. | Multiple wave/subgroup configurations and repeated runs; first demonstrate the removed ordering actually fails on MI250. |
| 3 | [AITER #6661](https://github.com/ROCm/aiter/pull/6661) | Strided packed views, the buffer/global-load decision, and large address offsets. | Equal element counts with different strides; accesses on both sides of the 2 GiB boundary. The exact upstream path is gfx950. |
| 3 | [rocWMMA #501](https://github.com/ROCm/rocWMMA/pull/501) | Cooperative fragment ownership and the layout transform's wave-count parameter. | One versus multiple cooperating waves and different fragment layouts. Isolate this issue from the other fixes in the same PR. |
| 3 | [CK #323](https://github.com/ROCm/composable_kernel/pull/323) | Multiple softmax reductions that reuse the same LDS scratch across waves. | Different tiles, repeated scratch reuse, and repeated executions that exercise inter-wave timing. |

The two CK masking cases are general mathematical/shape errors in AMD kernel
implementations. They should not be advertised as mechanisms exclusive to AMD.
Wave ordering, cooperative fragment layouts, and buffer/global-load boundaries
provide the stronger AMD-specific component.

## Harness capabilities and remaining extensions

The Level 1 evaluator retains contiguous int32 tensors and fixed row launches.
The new operator backend supports variable shapes, float64/int32 arrays,
editable host invocation and multiple device kernels in one `kernel.hip`,
queried workspace with guards, and repeated checks for intermittent faults.
It supports the six delivered tasks without reducing them to the old row ABI.

Add capabilities only as an extracted case needs them:

1. Multiple outputs such as attention output and LSE, and per-operation
   floating-point comparison rules for the softmax cases. Current operator
   references use exactly representable inputs and exact comparison.
2. Strided views, generated large inputs, and a small editable wrapper/helper
   file for the buffer-path selection case. Keep the evaluator and reference
   outside the editable task files. A small integer-only address simulation
   does not reproduce a large-address GPU bug.
3. Fault-specific stress configurations for further synchronization cases.
   Intermittent-fault validation is already supported: it records varying
   output hashes and requires an observed failure for each declared triggering
   configuration, while working/restored versions must pass every repeat.

Preserve the existing Level 1 path. Do not turn the project into a full Triton
compiler-repair benchmark just to incorporate compiler PRs. Those PRs can
motivate a kernel task when the same mechanism can be demonstrated in a small
HIP implementation; otherwise retain them as future candidates.

## Establishing actual difficulty

Use a fixed small model panel, the same feedback policy, and sufficient output
budget for the larger files. Compare correctness within each tier and report
attempts and token use. Do not count response truncation caused by a too-small
file budget as evidence of a difficult kernel bug.

Report success on additional inputs that vary the triggering condition:
dimensions, strides, tile boundaries, wave ownership, and numerical edge cases.
For races, report the actual number of executions and observed failures.

A model may replace a specialized operation with ordinary GPU code. Continue
to count a correct implementation as a functional repair, and separately
measure its runtime against the healthy implementation. This makes a slow
rewrite visible without inventing a rule that only the author's patch passes.

Difficulty labels describe the intended reasoning burden. They become supported
by evidence only after model evaluation. If a proposed Level 3 case is still
solved immediately, report that result and revise the next benchmark version;
do not silently change the case or discard its successful runs.
