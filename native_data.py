"""References on quantized inputs, independent of MFMA/tiling and mutations."""
import math
import random
import struct


def f32(value):
    return struct.unpack('<f', struct.pack('<f', value))[0]


def f16(value):
    return struct.unpack('<e', struct.pack('<e', value))[0]


def bf16(value):
    bits = struct.unpack('<I', struct.pack('<f', value))[0]
    bits = (bits + 0x7fff + ((bits >> 16) & 1)) & 0xffff0000
    return struct.unpack('<f', struct.pack('<I', bits))[0]


def tensor(dtype, values):
    return dict(dtype=dtype, values=values)


def output(name, dtype, values, shape, offset=0, tolerance=None):
    result = dict(name=name, dtype=dtype, values=values, shape=shape, byte_offset=offset)
    if tolerance:
        result['tolerance'] = dict(atol=tolerance[0], rtol=tolerance[1])
    return result


def attention(q, k, v, m, n, d, width):
    out = []
    for row in range(m):
        scores = [sum(q[row*d+j]*k[t*d+j] for j in range(d))/math.sqrt(d) for t in range(n)]
        peak = max(scores)
        weights = [math.exp(s-peak) for s in scores]
        total = sum(weights)
        probs = [f16(w/total) for w in weights]
        out.extend(f16(sum(probs[t]*v[t*width+j] for t in range(n))) for j in range(width))
    return out


def make_inputs(cid, test):
    p = test['params']
    rng = random.Random(test['seed'])
    def values(n, cast):
        return [cast(rng.uniform(-1.25, 1.25)) for _ in range(n)]
    if cid == 'amd055':
        m, n, d, width = p
        q, k, v = values(m*d, f16), values(n*d, f16), values(n*width, f16)
        expected = attention(q, k, v, m, n, d, width)
        return dict(inputs=dict(x=tensor('float16', q), y=tensor('float16', k), z=tensor('float16', v)),
                    outputs=[output('attention', 'float16', expected, [m, width], tolerance=(0.001, 0.002))],
                    output_bytes=m*width*2)
    if cid == 'amd057':
        rows, cols, stride, kind = p
        cast, dtype = (f16, 'float16') if kind == 0 else (bf16, 'bfloat16')
        logical = values(rows*cols, cast)
        if test.get('pattern') == 'zero':
            logical = [0.] * len(logical)
        physical = [cast(test.get('suffix', 64.))] * (rows*stride)
        quantized, scales = [], []
        for row in range(rows):
            vals = logical[row*cols:(row+1)*cols]
            physical[row*stride:row*stride+cols] = vals
            scale = f32(max(map(abs, vals))/127) or 1.
            scales.append(scale)
            quantized.extend(max(-127, min(127, round(f32(v/scale)))) for v in vals)
        offset = (rows*cols + 3)//4*4
        return dict(inputs=dict(x=tensor(dtype, physical), y=tensor('float32', [0.]), z=tensor('int32', [0])),
                    outputs=[output('quantized', 'int8', quantized, [rows, cols]),
                             output('scales', 'float32', scales, [rows], offset, (1e-8, 1e-6))],
                    output_bytes=offset+rows*4)
    if cid == 'amd059':
        groups, m, n, base, k1, tile0, delta = p
        a, b, result = [], [], []
        residual = values(groups*m*n, f32)
        for group in range(groups):
            k = (base + (group % 2)*delta)*k1
            aa, bb = values(m*k, bf16), values(k*n, bf16)
            a.extend(aa)
            b.extend(bb)
            result.extend(f32(sum(aa[row*k+j]*bb[j*n+col] for j in range(k))+
                              residual[group*m*n+row*n+col]) for row in range(m) for col in range(n))
        return dict(inputs=dict(x=tensor('bfloat16', a), y=tensor('bfloat16', b),
                                z=tensor('float32', residual)),
                    outputs=[output('gemm', 'float32', result, [groups, m, n], tolerance=(0.0002, 0.0001))],
                    output_bytes=groups*m*n*4)
    raise ValueError(cid)
