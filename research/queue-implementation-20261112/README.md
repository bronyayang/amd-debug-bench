# Implementing the preserved candidate queue

The work in this directory converts 18 entries from the November 11 shortlist
into authored HIP tasks. The original catalog remains an unchanged research
snapshot. `selection.json` records the selected entries; `source-records.json.gz`
archives the 19 source records inspected, including full captured patches.
`operators/queue-provenance.json` connects task IDs, candidate IDs and hashes.

The selection contains ten proposed L2 and eight proposed L3 tasks. The source
mechanism and complete task operation are documented in `operators/QUEUE.md`.
These are adaptations, not full builds of the faulty upstream library versions.
No model difficulty measurement follows from knowing the injection and repair.

## Selection adjustment

L3-06 (AITER #7472, padded query programs alias split statistics) was reviewed
but deferred. The upstream observation is a parallel write-order/rounding defect.
A deterministic overwrite toy would not reproduce that observation. L3-01
(AITER #6661) was implemented instead: real MI250 raw-buffer loads, strided keys
spanning more than 2 GiB, and a full attention operation. The task specifically
models a 31-bit descriptor-range contract. It is not the exact gfx950 compiler
path or the earlier production signed-virtual-address carry defect.

## Remaining original candidates

L2-03 (wave scan/reduction ordering), L2-11 (row-scale bounds) and L2-13
(allocator lifetime) remain unimplemented. L3-02/03/04/05/06/09/13/14/15/16 remain
unimplemented: cooperative fragments, two ordering cases, two other large-address
cases, padded-query aliasing, Stream-K workspace alignment, graph semaphore
lifetime and multi-GPU publication. They remain in the historical catalog.
This is an implementation batch toward the existing 12-per-tier target, not a
claim that all 31 original designs have become validated benchmark tasks.

## Scope retained by these adaptations

- L2-01 retains score construction, masking, softmax, and value projection.
- L2-02 retains tiled online softmax, additive negative-infinity bias, output and
  LSE, including fully suppressed rows.
- L2-04 retains vector-tail scale contamination; the separate output-byte
  overrun in the upstream patch is not injected in this task.
- L2-05 retains BF16 intermediate rounding and the FP32 gamma product.
- L2-06 retains grouped K0/K1 dispatch, a main-loop/tail pipeline and epilogue.
- L2-07 uses actual packed-byte writes and guard corruption; signed INT4 replaces
  native FP4 numerical encoding, which MI250 does not support.
- L2-08/12 retain storage transforms plus consumers and runtime wrapper choices.
- L2-09 retains split first/second moments and normalization, without full mHC.
- L2-10 executes actual AMD DPP row controls in wave/block reductions.
- L3-07 keeps a materialized split producer/reducer and fused multiply/add
  epilogue. It is related to amd049's split-K family, not an independent family.
- L3-08 keeps LDS counts, padded prefix offsets and stable route remapping.
  Neighboring scratch slots bound invalid sentinel writes for safe observation.
- L3-10 keeps radix-pass histogram reuse and pivot-dependent output cardinality.
  Pivot arbitration is deterministic; the original rocPRIM parallel race is not
  reproduced.
- L3-11 computes dQ/dK/dV and retains the separate saved-O/dO preprocessing stage.
- L3-12 keeps page-table gather, physical K/V placement and attention.
- L3-17 retains producer early return and merge consumption of empty splits.
- L3-18 retains sorting, reverse routes, weighted projections and scatter.
  Controlled dirty workspace represents stale route indices; graph replay and
  a full upstream allocator-lifetime reproduction are outside this extraction.
