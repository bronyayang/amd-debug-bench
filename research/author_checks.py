#!/usr/bin/env python3
"""Independent CPU checks of source-derived benchmark evaluation pitfalls.

These mathematical witnesses do not reproduce GPU accesses, races, compiler
behavior, or complete upstream operators. They add no benchmark tasks.
"""

import argparse
import itertools
import json
import math
from pathlib import Path
import struct


def f32(x):
    try:
        return struct.unpack('f', struct.pack('f', x))[0]
    except OverflowError:
        return math.copysign(math.inf, x)


def sparse_default():
    patterns = [()] + [(i,) for i in range(4)] + list(itertools.combinations(range(4), 2))
    failures = []
    for positions in patterns:
        a = [7 if i in positions else 0 for i in range(4)]
        values, indices = [a[2], a[3]], [2, 2]
        slot = 0
        for i, value in enumerate(a):
            if value:
                values[slot], indices[slot] = value, i
                slot += 1
        # Different B entries reveal both duplicated and misplaced values.
        b = [1, 3, 5, 11]
        expected = sum(x * y for x, y in zip(a, b))
        faulty = sum(v * b[i] for v, i in zip(values, indices))
        fixed = sum(v * b[i] for v, i in zip(values[:slot], indices[:slot]))
        assert fixed == expected
        if faulty != expected:
            failures.append(dict(positions=positions, expected=expected, faulty=faulty))
    assert [f['positions'] for f in failures] == [(3,)]
    return dict(patterns=len(patterns), failures=failures,
                note='This scalar extraction proves the position-3 default error. '
                     'Reported position-2 behavior needs the native sparse instruction contract; '
                     'it is not established by this scalar model.')


def packed_granularity():
    packed = [0x10] * 4
    logical = list(itertools.chain.from_iterable((b >> 4, b & 15) for b in packed))
    groups = [logical[i:i + 4] for i in range(0, len(logical), 4)]
    assert all(sum(x != 0 for x in g) == 2 for g in groups)
    assert sum(b != 0 for b in packed) == 4
    return dict(bytes=packed, logical_groups=groups, old_nonzero_bytes=4,
                old_survivor_capacity=2,
                note='Valid logical 2:4 groups exceed a two-slot byte-level survivor array.')


def scale_range():
    rows = []
    # Each dot is 32 products. Exact powers of two avoid a reference rounding ambiguity.
    for ca, cb, mantissa_exp in [(192, 192, -14), (0, 100, 15)]:
        dot = math.ldexp(32.0, 2 * mantissa_exp)
        ea, eb = ca - 127, cb - 127
        scale = f32(f32(math.ldexp(1.0, ea)) * f32(math.ldexp(1.0, eb)))
        faulty = f32(dot * scale)
        expected = f32(math.ldexp(dot, ea + eb))
        assert math.isfinite(expected) and expected != 0 and faulty != expected
        rows.append(dict(codes=[ca, cb], mantissa_exponent=mantissa_exp,
                         faulty=str(faulty), expected=expected,
                         expected_power_of_two=math.log2(expected)))
    assert math.isnan(0.0 * math.inf)
    return dict(witnesses=rows, zero_times_overflowed_scale='nan',
                note='Checks finite output lost by intermediate f32 scale multiplication; '
                     'does not prove the proposed full IEEE single-rounding repair.')


def scratch_alignment():
    alignment, payload = 8, 64
    rows = []
    for residue in range(alignment):
        shift = (-residue) % alignment
        required = payload + alignment - 1
        assert (residue + shift) % alignment == 0
        assert shift + payload <= required
        rows.append(dict(residue=residue, shift=shift,
                         pointer_only_fix_overrun=max(0, shift + payload - payload)))
    return dict(alignment=alignment, payload=payload, queried_bytes=required, offsets=rows,
                note='A physical-base shift also needs size-query headroom; no scan race modeled.')


def pair_bounds():
    extent, offset, vector_length = 6, 4, 8
    valid = [i for i in range(0, vector_length, 2) if 0 <= offset + i and offset + i + 2 <= extent]
    whole_vector = list(range(0, vector_length, 2)) if offset + vector_length <= extent else []
    assert valid == [0] and whole_vector == []
    straddle_offset = 5
    assert straddle_offset < extent and straddle_offset + 2 > extent
    return dict(extent=extent, offset=offset, vector_length=vector_length,
                valid_pair_offsets=valid, whole_vector_rejection_keeps=whole_vector,
                first_element_only_admits_straddling_pair=True,
                note='BF16 packed-pair bounds differ from both whole-vector and first-element checks.')


def moe_coverage():
    allocated, padding, stage2_k = 640, 64, 128
    actual = allocated - padding
    required = min(allocated, math.ceil(actual / stage2_k) * stage2_k)
    rows = []
    for interleaved, tile_n in itertools.product([False, True], [32, 64, 128]):
        stage2_padding = (-actual) % stage2_k
        divisor = tile_n if interleaved else 2 * tile_n
        columns_per_tile = tile_n // 2 if interleaved else tile_n
        old_tiles = math.ceil((2 * actual + stage2_padding) / divisor)
        fixed_tiles = math.ceil(2 * required / divisor)
        assert fixed_tiles * columns_per_tile >= required
        rows.append(dict(interleaved=interleaved, tile_n=tile_n,
                         old_written=old_tiles * columns_per_tile,
                         fixed_written=fixed_tiles * columns_per_tile,
                         required=required))
    assert next(r for r in rows if r['interleaved'] and r['tile_n'] == 64)['old_written'] == 608
    return dict(configurations=rows, note='Host launch-unit derivation only; no allocator or FP8 execution.')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output', type=Path)
    args = p.parse_args()
    out = dict(kind='cpu_author_reasoning_checks_not_gpu_validation',
               sources=['https://github.com/ROCm/composable_kernel/pull/3759',
                        'https://github.com/ROCm/rocm-libraries/pull/14239',
                        'https://github.com/ROCm/rocm-libraries/pull/11293',
                        'https://github.com/ROCm/rocm-libraries/pull/12594',
                        'https://github.com/ROCm/aiter/pull/6598'],
               sparse_defaults=sparse_default(), packed_granularity=packed_granularity(),
               scale_range=scale_range(), scratch_alignment=scratch_alignment(),
               pair_bounds=pair_bounds(), moe_coverage=moe_coverage())
    data = json.dumps(out, indent=2, allow_nan=False) + '\n'
    if args.output:
        args.output.write_text(data)
    else:
        print(data, end='')


if __name__ == '__main__':
    main()
