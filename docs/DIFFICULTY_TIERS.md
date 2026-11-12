# Three repair-scope levels

The existing 48 tasks form **Level 1: isolated mechanism repairs**. The first
three-task model pilot was easy for most models; it did not establish that all
48 tasks are equally easy. Keep its results and definitions unchanged.

The current runnable benchmark has **48 L1, 12 L2, and 12 L3
tasks: 72 total**. The 24 operator tasks are validated on MI250: the
[first six](../operators/README.md) plus [18 from the preserved queue](../operators/QUEUE.md).
Three of those operators now have [native-precision implementations](../operators/NATIVE.md).
Model performance within these levels remains unmeasured.

The earlier [expanded PR catalog](../research/amd-prs-expanded-20261111/README.md)
contains **31 candidate designs: 13 proposed L2 and 18 proposed L3**, selected
from 64 reviewed PR records. This includes the original six candidates below.
That research snapshot has been preserved. Eighteen of its designs are now
implemented and validated: ten L2 and eight L3. The original six operator tasks
use different source records from the later research. Thirteen older designs
remain pending. Related mechanisms still overlap; task count is not a count
of independent production root-cause families.

| Level | Runnable and GPU-validated | Earlier candidate designs still pending | Implementation target |
|---|---:|---:|---:|
| L1 | 48 | — | 48 |
| L2 | 12 | 3 | At least 12 — reached |
| L3 | 12 | 10 | At least 12 — reached |

The 72-task implementation target is reached. Each new queue task has four
visible and six hidden configurations, checked with five repetitions of healthy,
faulty and restored sources. See the [validation record](../results/queue-mi250-20261112/README.md).
Candidate counts are not runnable task counts or guarantees of model difficulty.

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

The implemented subset includes single-GPU operators, multiple-stage numerical
cases, actual DPP operations and a >2 GiB strided-key buffer-load case. Cooperative
fragments, rare races, allocator lifetime, graph replay, and multi-GPU
synchronization remain extensions needing separate reproduction effort.
The catalog distinguishes direct AMD semantics from general bugs in AMD libraries,
and exact upstream paths from proposed HIP adaptations for MI250.

The target of 12 validated tasks per harder tier has been met. Measure model
repair performance before claiming that these tasks achieve the intended
difficulty. Keep the remaining designs and all validation attempts available.

## Original six extraction candidates

The table below preserves the original six source-derived designs. CK #3564,
CK #3326 and AITER #6661 are now represented by amd055, amd056 and amd065.
The other three remain candidates.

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
The operator backends support variable shapes, FP16/BF16/FP32/FP64/int32 arrays,
editable host invocation and multiple device kernels in one `kernel.hip`,
mixed output fields, queried workspace with guards, and repeated checks for intermittent faults.
It supports all 24 operator tasks without reducing them to the old row ABI.

Current support and remaining work:

1. Attention output/LSE and dQ/dK/dV are now represented by explicitly described
   output slices, with per-operation floating-point comparison rules.
2. Strided storage and real GPU allocations above 2 GiB are now supported.
   The evaluator and reference remain outside editable task files. The large
   address task executes actual raw-buffer and global loads.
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

We categorize tasks into three levels based on repair scope and evaluate model
performance separately within each level. An L3 task solved on the first attempt
remains L3. Neither patch length nor model success determines category membership.
Model experiments can test whether broader repair scope tends to be harder; they
are not required to assign a scope label. Never discard successful runs to make a
category appear harder.
