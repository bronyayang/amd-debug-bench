"""Independent scalar CPU references for the expanded corpus (no GPU imports)."""
import random


def i32(value):
    value = int(value) & 0xffffffff
    return value if value < 0x80000000 else value - 0x100000000


def bytes_of(value, signed=False):
    b = [(value >> (8*j)) & 255 for j in range(4)]
    return [x-256 if signed and x >= 128 else x for x in b]


def pack_bytes(values):
    return i32(sum((value & 255) << (8*j) for j,value in enumerate(values)))


def signal(pattern, row, rng):
    values = [rng.randrange(1,9) for _ in range(64)]
    if pattern == 'none': return [0]*64
    if pattern == 'lower': return values[:32]+[0]*32
    if pattern == 'upper': return [0]*32+values[32:]
    if pattern == 'all': return values
    if pattern == 'mixed':
        values = [v*rng.randrange(2) for v in values]
        values[47] = 3
        return values
    if pattern.startswith('lane'):
        return [3 if lane == int(pattern[4:]) else 0 for lane in range(64)]
    raise ValueError(f'Unknown signal pattern: {pattern}')


def make_inputs(spec, config):
    kind, pattern = spec['data'], config['pattern']
    rows, width = config['groups'], spec.get('row_width',64)
    rng = random.Random(config['seed'])
    xs, auxiliary, references = [], [], []
    for row in range(rows):
        # Separate address errors from accidental value collisions, while varying values by seed.
        offset = 1000*(row+1) + rng.randrange(1,100)*100
        x = [offset+3*lane+1 for lane in range(width)]
        aux = [lane % 64 for lane in range(width)]
        if kind in ('count','first','last','membership','prefix_count','scan','all_vote','row_max'):
            x = signal(pattern,row,rng)
            aux = [0]*64
            positive = [int(v>0) for v in x]
            indices = [i for i,v in enumerate(x) if v>0]
            if kind == 'count': result = [sum(positive)]*64
            elif kind == 'first': result = [indices[0] if indices else -1]*64
            elif kind == 'last': result = [indices[-1] if indices else -1]*64
            elif kind == 'membership': result = positive
            elif kind == 'all_vote': result = [int(all(positive))]*64
            elif kind == 'row_max': result = [max(x)]*64
            elif kind == 'prefix_count': result = [sum(positive[:i]) for i in range(64)]
            else: result = [sum(x[:i+1]) for i in range(64)]
        elif kind in ('dot','dot_bias','dot_saturate','interleave','byte_reverse'):
            x, aux, result = [], [], []
            for lane in range(width):
                a = [rng.randrange(1,13) for _ in range(4)]
                b = [rng.randrange(15,28) for _ in range(4)]
                if pattern == 'zeros': a=b=[0]*4
                elif pattern == 'top_zero': a[3]=0
                elif pattern == 'signed': a[1]=-rng.randrange(1,20); b[2]=-rng.randrange(1,20)
                elif pattern == 'negative': a=[-v for v in a]; b=[-v for v in b]
                elif pattern == 'mixed_sign': a[0]=-32; b[0]=19; a[3]=15; b[3]=-17
                elif pattern == 'identical': b=a[:]
                elif pattern == 'repeat16': a[2:]=a[:2]; b[2:]=b[:2]
                elif pattern == 'palindrome': a[2:]=a[:2][::-1]
                elif pattern == 'small': a=[1,2,1,2]; b=[1,1,1,1]
                elif pattern == 'large_positive': a=[100]*4; b=[90]*4
                elif pattern == 'large_negative_pair': a=[-100]*4; b=[-90]*4
                elif pattern == 'mixed_large': a=[100,-100,100,-100]; b=[90,-90,90,-90]
                elif pattern not in ('positive','distinct'): raise ValueError(pattern)
                px, pa = pack_bytes(a), pack_bytes(b)
                x.append(px); aux.append(pa)
                if kind.startswith('dot'):
                    value = sum(a*b for a,b in zip(bytes_of(px,True),bytes_of(pa,True)))
                    if kind == 'dot_bias': value += (px >> 24) & 255
                    elif kind == 'dot_saturate': value = min(2147483647,max(-2147483648,value+2147483135))
                elif kind == 'interleave': value = pack_bytes(bytes_of(px)[:2]+bytes_of(pa)[:2])
                else: value = pack_bytes(bytes_of(px)[::-1])
                result.append(i32(value))
        elif kind in ('subgroup_scan','subgroup_sum'):
            group_width = int(pattern[5:]) if pattern.startswith('width') else 16
            aux = [group_width]*64
            x = [(lane//group_width+1)*(row+1) for lane in range(64)]
            if pattern == 'zero_values': x=[0]*64
            result=[]
            for lane in range(64):
                start=lane//group_width*group_width
                end=lane+1 if kind=='subgroup_scan' else start+group_width
                result.append(sum(x[start:end]))
        elif kind == 'weighted_sum':
            x = [rng.randrange(1,9) for _ in range(64)]
            if pattern=='uniform': aux=[3]*64
            elif pattern=='zero_values': x=[0]*64; aux=list(range(64))
            elif pattern=='varying': aux=[1]+[2]*63
            elif pattern=='alternating': aux=[1+(i%2) for i in range(64)]
            elif pattern=='upper_weights': aux=[1]*32+[4]*32
            else: raise ValueError(pattern)
            result=[sum(a*b for a,b in zip(x,aux))]*64
        elif kind in ('sign_transform','masked_store'):
            if pattern=='uniform': aux=[1]*64
            elif pattern=='alternating': aux=[i%2 for i in range(64)]
            elif pattern=='low': aux=[1]*16+[0]*48
            else: aux=[int(v>0) for v in signal(pattern,row,rng)]
            result=[v if flag else (-v if kind=='sign_transform' else 0) for v,flag in zip(x,aux)]
        else:
            if pattern == 'constant': x=[7]*width
            elif pattern == 'zero_values': x=[0]*width
            elif pattern == 'same_rows': x=[100+lane for lane in range(width)]
            elif pattern == 'halves_equal': x=[1000*(row+1)+100+lane%64 for lane in range(width)]
            elif pattern == 'negative': x=[-v for v in x]
            if pattern in ('constant','zero_values','same_rows','halves_equal','negative','identity'):
                pass
            elif pattern == 'zero': aux=[0]*width
            elif pattern == 'last': aux=[63]*width
            elif pattern == 'uniform': aux=[rng.randrange(1,64)]*width
            elif pattern == 'reverse': aux=[63-lane%64 for lane in range(width)]
            elif pattern == 'rotate': aux=[(lane+17)%64 for lane in range(width)]
            elif pattern == 'rotate3': aux=[(lane+3)%64 for lane in range(width)]
            elif pattern == 'upper': aux=[32+lane%32 for lane in range(width)]
            elif pattern == 'low': aux=[lane%16 for lane in range(width)]
            elif pattern == 'permute':
                permutation=list(range(64)); rng.shuffle(permutation)
                aux=permutation*(width//64)
            elif pattern == 'aligned': aux=[4*(lane%16) for lane in range(width)]
            elif pattern == 'aligned_reverse': aux=[60-4*(lane%16) for lane in range(width)]
            elif pattern == 'aligned_upper': aux=[32+4*(lane%8) for lane in range(width)]
            elif pattern.startswith('mask'): aux=[int(pattern[4:])]*width
            elif pattern.startswith('distance'): aux=[int(pattern[8:])]*width
            elif pattern.startswith('window'): aux=[int(pattern[6:])]*width
            elif pattern.startswith('lane'): aux=[int(pattern[4:])]*width
            else: raise ValueError(pattern)
            if kind == 'copy': result=x[:]
            elif kind == 'dpp_difference': result=[x[i]-x[i-1] if 0<i%16<15 else 0 for i in range(64)]
            elif kind == 'quad_reverse': result=[x[(i//4)*4+3-i%4] for i in range(64)]
            elif kind == 'row_reverse': result=[x[(i//16)*16+15-i%16] for i in range(64)]
            elif kind == 'gather': result=[x[index] for index in aux]
            elif kind == 'two_wave_gather': result=[x[(lane//64)*64+aux[lane]] for lane in range(width)]
            elif kind == 'broadcast': result=[x[aux[0]]]*width
            elif kind == 'window': result=[x[aux[0]+lane%32] for lane in range(width)]
            elif kind == 'xor_sum': result=[x[lane]+x[lane^aux[0]] for lane in range(width)]
            elif kind in ('difference_up','difference_down'):
                if pattern=='constant': aux=[1]*64
                d=aux[0]
                if kind=='difference_up': result=[x[lane]-x[lane-d] if lane>=d else 0 for lane in range(64)]
                else: result=[x[lane+d]-x[lane] if lane+d<64 else 0 for lane in range(64)]
            else: raise ValueError(kind)
        assert len(x)==len(aux)==len(result)==width
        assert all(-2147483648 <= v <= 2147483647 for v in x+aux+result)
        xs.append(x); auxiliary.append(aux); references.append(result)
    return xs, auxiliary, references
