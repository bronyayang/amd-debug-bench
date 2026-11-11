#!/usr/bin/env python3
"""Check three PR-derived trigger conditions using integer arithmetic only.

These are construction experiments, NOT GPU executions or LLM repair tasks.
They establish useful inputs for future reproducers without claiming that a
particular compiler, ISA instruction, or GPU race has been reproduced.
"""
import argparse
from collections import Counter
import itertools
import json
import math
from pathlib import Path


def packed_view_span():
    """AITER #6661: logical element count understates a strided view's span."""
    records = []
    for blocks, packed in [(1000, True), (40000, False), (40000, True)]:
        shape = (blocks, 16, 8, 128)
        # Packed storage is [blocks, heads, tokens, 2 * head_dim], then
        # transposed to [blocks, tokens, heads, 2 * head_dim] and split.
        strides = (32768, 256, 4096, 1) if packed else (16384, 1024, 128, 1)
        logical_bytes = math.prod(shape) * 2
        span_bytes = (1 + sum((n - 1) * s for n, s in zip(shape, strides))) * 2
        limit = 2**31 - 1
        records.append(dict(blocks=blocks, packed=packed, shape=shape,
                            strides=strides, logical_bytes=logical_bytes,
                            span_bytes=span_bytes,
                            old_buffer_route=logical_bytes <= limit,
                            span_checked_buffer_route=span_bytes <= limit))
    assert all(r['old_buffer_route'] == r['span_checked_buffer_route'] for r in records[:2])
    assert records[2]['old_buffer_route'] and not records[2]['span_checked_buffer_route']
    return dict(source='https://github.com/ROCm/aiter/pull/6661', cases=records,
                interpretation='Proves the route predicate differs; no large allocation or GPU load was performed.')


def padded_query_ownership():
    """AITER #7472: in-range padding rows can belong to another program."""
    records = []
    for ratio, query_length in [(4, 17), (3, 4), (3, 17)]:
        block_m = 16
        block_q = block_m // ratio
        old, fixed = Counter(), Counter()
        for program in range(math.ceil(query_length / block_q)):
            for row in range(block_m):
                local_query, head = divmod(row, ratio)
                query = program * block_q + local_query
                if query < query_length:
                    old[(query, head)] += 1
                    if local_query < block_q:
                        fixed[(query, head)] += 1
        expected = {(q, h) for q in range(query_length) for h in range(ratio)}
        assert set(fixed) == expected and all(v == 1 for v in fixed.values())
        records.append(dict(query_heads_per_kv_head=ratio, query_length=query_length,
                            block_m=block_m, block_q=block_q,
                            duplicate_old_owners=[dict(query=q, head=h, writers=n)
                                                  for (q, h), n in sorted(old.items()) if n > 1],
                            fixed_has_one_owner_per_query_head=True))
    assert not records[0]['duplicate_old_owners'] and not records[1]['duplicate_old_owners']
    assert records[2]['duplicate_old_owners']
    return dict(source='https://github.com/ROCm/aiter/pull/7472', cases=records,
                interpretation='Enumerates duplicate writers; does not simulate scheduling or reproduce output nondeterminism.')


def overlapping_layout_bases():
    """Triton #11566: an inner additive offset overlaps an outer XOR basis."""
    # Values are from the upstream regression's layout bases. The full Triton
    # classifier is deliberately not reimplemented here: enumerate addresses
    # to witness why its old partition can be invalid.
    small_basis, outer_basis = 0x100, 0x510
    records = []
    for dynamic, take_small, take_outer in itertools.product((0, 0x10), (False, True), (False, True)):
        small = small_basis if take_small else 0
        outer = outer_basis if take_outer else 0
        xor_address = dynamic ^ outer ^ small
        old_partition_address = (dynamic ^ outer) + small
        records.append(dict(dynamic=dynamic, take_small=take_small, take_outer=take_outer,
                            xor_address=xor_address, old_partition_address=old_partition_address,
                            agrees=xor_address == old_partition_address))
    assert all(r['agrees'] for r in records if not (r['take_small'] and r['take_outer']))
    assert all(not r['agrees'] for r in records if r['take_small'] and r['take_outer'])
    return dict(source='https://github.com/triton-lang/triton/pull/11566', cases=records,
                interpretation='Shows a concrete layout-address mismatch; no compiler lowering or LDS instruction was executed.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = dict(gpu_execution_performed=False, llm_evaluation_performed=False,
                  benchmark_cases_added=0,
                  experiments=[packed_view_span(), padded_query_ownership(), overlapping_layout_bases()])
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print('Three trigger-condition experiments passed; zero GPU benchmark cases added.')


if __name__ == '__main__':
    main()
