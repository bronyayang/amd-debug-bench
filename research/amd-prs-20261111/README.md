# AMD kernel fixes as a source of harder tasks

This investigation used 14 GitHub PR searches, returning 96 distinct results,
and inspected metadata and changed-file lists for 20 merged PRs. The selected
source diffs were read to identify the actual fix, rather than relying on the
title alone. Seventeen PRs expose text patches; three only update code objects.

The result is a [three-tier design](../../docs/DIFFICULTY_TIERS.md) and a pinned
[candidate catalog](sources.json). No new GPU-admitted or LLM-evaluated tasks
are claimed in this investigation.

## What the real fixes suggest

The most useful difficulty is the distance between the symptom and the broken
assumption. A small change can repair a large reasoning error:

- **Layout and address range:** [AITER #6661](https://github.com/ROCm/aiter/pull/6661)
  selected buffer loads by logical element count. Packed K/V views had fewer
  than 2 GiB of elements but reached past 2 GiB through their strides. The final
  diff uses `max_addressable_bytes`, although the PR description describes an
  earlier helper named `_byte_span`. Preserve the dispatch decision and real
  address boundary in an adapted task.
- **Shape and fused stages:** [CK #3564](https://github.com/ROCm/composable_kernel/pull/3564)
  constructs an attention mask from the wrong descriptor. The patch is one
  line, but the model should see enough of the fused operator to determine
  which matrix's extent is required. A one-line scalar exercise would lose
  that context.
- **Numerical modes:** [CK #3326](https://github.com/ROCm/composable_kernel/pull/3326)
  handles a zero softmax denominator and extends protection to elementwise bias
  masking. A model must repair both output normalization and the LSE contract.
  This is a general numerical issue in an AMD implementation.
- **Cooperative ownership:** [rocWMMA #501](https://github.com/ROCm/rocWMMA/pull/501)
  propagates `WaveCount` into transforms and operates on only the local fraction
  of an interleaved fragment. It also fixes an unrelated returned reference to
  a temporary. Extract one coherent issue; a PR is not automatically one bug.
- **LDS lifetime:** [CK #323](https://github.com/ROCm/composable_kernel/pull/323)
  adds synchronization around successive softmax reductions. The same scratch
  cannot be overwritten while other waves still read it. [rocPRIM #348](https://github.com/ROCm/rocPRIM/pull/348)
  similarly separates shared-memory read and write phases with wave barriers.
  Replacing a missing barrier with an artificial arithmetic mismatch would not
  preserve the real mechanism.
- **Work ownership despite valid addresses:** [AITER #7472](https://github.com/ROCm/aiter/pull/7472)
  prevents padded rows from writing another program's split-KV statistics.
  The writes can remain inside the tensor while still being invalid. Its
  regression repeats attention 20 times and checks bitwise equality.
- **Layout algebra:** [Triton #11566](https://github.com/triton-lang/triton/pull/11566)
  fixes transitive overlap between additive and XOR register bases. The
  regression supplies concrete basis values that can guide a layout task.
  This is an AMD-backend compiler fix, not an existing HIP-kernel repair task.
- **Instruction completion versus synchronization:** [Triton #11765](https://github.com/triton-lang/triton/pull/11765)
  replaces a bare `s_barrier` with the local-memory cluster barrier so that LDS
  reads finish before reuse. [Triton #10194](https://github.com/triton-lang/triton/pull/10194)
  recomputes async waits after scheduling changes. These motivate Level 3,
  but their exact compiler paths need a different environment from our current
  kernel evaluator.

## Architecture and source availability matter

The catalog records an adaptation judgment for every candidate. None has a
local MI250 reproduction yet.

- [AITER #6736](https://github.com/ROCm/aiter/pull/6736) depends on gfx950 FP8
  MFMA K granularity and dispatch/layout conditions. MI250 cannot directly
  execute that instruction path.
- [Triton #11904](https://github.com/triton-lang/triton/pull/11904) fixes float64
  buffer atomic-exchange lowering. The author reports AMD compile-only checks
  and explicitly states that AMD runtime testing was unavailable. Do not turn
  that into a hardware-validation claim.
- [rocPRIM #491](https://github.com/ROCm/rocPRIM/pull/491) discusses cache-bypassing
  synchronization for MI300 performance and restores APIs. The inspected
  evidence does not establish a standalone numerical bug, so it is not selected
  as a correctness case.
- AITER [#6481](https://github.com/ROCm/aiter/pull/6481),
  [#6528](https://github.com/ROCm/aiter/pull/6528), and
  [#7574](https://github.com/ROCm/aiter/pull/7574) expose useful address-carry,
  partial-tile, and LDS-race descriptions, but their changed files are binaries.
  They can motivate a clearly labeled synthetic adaptation; they are not
  directly reversible public source cases.

## Three executable trigger experiments

`probe_conditions.py` implements independent integer-arithmetic checks for
three candidate mechanisms. They run locally without ROCm:

```bash
python3 research/amd-prs-20261111/probe_conditions.py \
  --output research/amd-prs-20261111/trigger-results.json
```

The [recorded output](trigger-results.json) shows:

1. The packed-view example has **1,310,720,000 logical bytes** but spans
   **2,621,439,744 bytes**. Element-count and span-based route checks disagree;
   contiguous and small packed controls agree.
2. With 3 query heads per KV head, 16 physical rows, and 17 queries, padding
   creates duplicate owners for `(query, head)` entries `(5, 0)`, `(10, 0)`, and
   `(15, 0)`. The added ownership bound removes those duplicates. A four-head
   ratio and a short query control have no duplicates.
3. The layout bases `0x100` and `0x510` produce different addresses when the
   former is moved into an additive offset: with a zero dynamic base, `0x610`
   is produced instead of `0x410`. Selecting either basis alone hides the issue.

These checks establish useful triggering inputs. They do not execute buffer
loads, reproduce GPU races, or validate compiler changes. They are not counted
as benchmark tasks.

## Preserving provenance

`sources.json` contains the search queries, returned URLs, merge dates, PR head
SHAs, merge SHAs, changed paths, blob SHAs, and hashes of the available diff
patches. It also records proposed tiers and why a candidate is selected,
reserved, or excluded. Those judgments are ours, not upstream annotations.

To inspect a candidate again, use its pinned PR information, for example:

```bash
gh api repos/ROCm/aiter/pulls/6661
gh api 'repos/ROCm/aiter/pulls/6661/files?per_page=100'
```

When extracting source, use a pinned revision and preserve its license. A
reduced implementation inspired by a PR must be labeled as an adaptation,
separately from an exact replay of the upstream buggy and fixed revisions.

The current benchmark's 48 task definitions and all existing model results
remain unchanged. The initial c10-08 SSH check timed out during banner exchange;
no GPU workload was started as part of this investigation.
