"""Independent scalar references for operator tasks; no GPU/healthy-source imports."""
import random
import struct


def bf16(value):
    bits = struct.unpack('<I', struct.pack('<f', value))[0]
    bits = (bits + 0x7fff + ((bits >> 16) & 1)) & 0xffff0000
    return struct.unpack('<f', struct.pack('<I', bits))[0]


def make_operator_inputs(cid, test):
    p = test['params']
    rng = random.Random(test['seed'])
    def values(n):
        return [rng.randrange(-9, 10) / 4 for _ in range(n)]
    if cid in ('amd049', 'amd050'):
        m,n,k = p[:3]
        a,b,c = values(m*k),values(k*n),values(m*n)
        ref = [p[5]/4 * sum(a[r*k+q]*b[q*n+j] for q in range(k)) + p[6]/4*c[r*n+j]
               for r in range(m) for j in range(n)]
        x = [a[r*k+q] for q in range(k) for r in range(m)] if cid=='amd050' and p[3] else a
        y = [b[q*n+j] for j in range(n) for q in range(k)] if cid=='amd050' and p[4] else b
        return x,y,c,ref,[m,n]
    if cid == 'amd051':
        t,e,k,n,_ = p
        x,w = values(t*k),values(e*k*n)
        routes = [0.0]*(t*e)
        for token in range(t):
            for expert in {(token*3)%e, (token*7+1)%e, e-1}:
                routes[token*e+expert] = (1+(token+expert)%3)/4
        ref = [sum(routes[token*e+expert] *
                   sum(x[token*k+q]*w[(expert*k+q)*n+j] for q in range(k))
                   for expert in range(e)) for token in range(t) for j in range(n)]
        return x,w,routes,ref,[t,n]
    if cid == 'amd052':
        t,k,h,pad,n,layout,_ = p
        x,gate,up,down = values(t*k),values(h*k),values(h*k),values(h*n)
        hidden = [[max(0,sum(x[token*k+q]*gate[col*k+q] for q in range(k))) *
                   sum(x[token*k+q]*up[col*k+q] for q in range(k))
                   for col in range(h)] for token in range(t)]
        ref = [sum(hidden[token][q]*down[q*n+j] for q in range(h))
               for token in range(t) for j in range(n)]
        weights = [v for col in range(h) for row in (gate[col*k:(col+1)*k],up[col*k:(col+1)*k]) for v in row] if layout else gate+up
        return x,weights,down+[0.] * ((pad-h)*n),ref,[t,n]
    if cid == 'amd053':
        rows,cols = p[:2]
        x,y=values(rows*cols),values(cols)
        return x,y,[0.],[bf16(sum(x[r*cols+c]*y[c] for c in range(cols))) for r in range(rows)],[rows]
    if cid == 'amd054':
        count=p[0]
        # Structured counts vary across tile boundaries, with an independent sequential prefix.
        x=[(i*17+test['seed'])%7 for i in range(count)]
        y=[(i*3+test['seed'])%29-14 for i in range(count)]
        ref=[]
        total=0
        for value,base in zip(x,y):
            ref.append(total+base)
            total += value
        return x,y,[0],ref,[count]
    raise ValueError(cid)
