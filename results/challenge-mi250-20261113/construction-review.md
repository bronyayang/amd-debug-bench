# Construction review

The final nine definitions passed 1,134 recorded operator invocations: 378 healthy
passes, 378 restored passes, 267 expected numerical failures from faulty sources,
and 111 passing fault configurations. All observed input/output/workspace guard
checks passed. The initial version of ch002 and its incorrect empty-row
expectation are retained in the first evidence archive; its correction preceded
all model calls.

The CPU references operate on logically indexed, already quantized inputs. They
do not reproduce the GPU tile schedules, lane mapping, swizzles, split-K launch
arithmetic, or workspace layout. Local tests check invariance to physical input
strides, transposition, padding and GEMM split settings, as well as empty attention
rows and zero normalization rows.

Static review of the healthy implementations:

- Attention: each MFMA tile's 64 lanes own four distinct output elements per
  lane. Both LDS writers and consumers use the same swizzle. All 128 softmax
  threads reach both shared-memory barriers. The two wave partials are merged
  before probability/LSE output. The empty-row path writes zero probabilities
  and negative-infinity LSE, as explicitly required by the operation contract.
- GEMM: each group/split/tile has separate workspace ownership. The selected
  MFMA output mapping writes each valid partial exactly once. Empty partitions
  write zero accumulators. The merge has one thread per logical output. Vector
  dimensions and group physical prefixes are independent of logical output
  layout.
- Normalization: aligned eight-element input loads stay inside the declared
  physical row stride, with logical-tail masking for statistics. Block sums and
  maxima use four complete 64-lane waves and shared-memory barriers. Statistics,
  normalized workspace, INT8 output, scales and FP16 output have distinct
  ownership and storage extents. Partial input padding has no logical meaning.

This is source review and finite testing, not a race detector or proof. The
checker can still miss same-value concurrent writes or defects outside the
tested configurations. Model patches retain their original numerical scores;
any additional static concerns are recorded separately. There is no performance
threshold, so a correct alternate GPU implementation remains admissible.

All three model conditions use the same parser and output comparisons. The
allowed includes are stated explicitly in each prompt. INT8 comparisons allow
an error of one quantization level; the FP16 normalized values and FP32 scales
are also checked independently. Attention LSE is checked separately from its
projected output. These declared tolerances were validated and frozen before
model evaluation.
