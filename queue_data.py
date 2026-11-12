"""Independent mathematical references and storage constructors for queue tasks.

No mutation, GPU source, partition plan, or expected-failure flag is consulted.
"""
import math
import random
import struct
from operator_data import bf16


def f32(x):
    return struct.unpack('<f',struct.pack('<f',x))[0]


def probabilities(scores):
    peak=max(scores)
    if peak == -math.inf:
        return [0.]*len(scores),-math.inf
    weights=[math.exp(s-peak) for s in scores]
    total=sum(weights)
    return [w/total for w in weights],peak+math.log(total)


def attention(q,k,v,m,n,d,width,bias=None,scaled=True):
    output=[]; lse=[]; probs=[]
    for r in range(m):
        score=[sum(q[r*d+j]*k[t*d+j] for j in range(d))/(math.sqrt(d) if scaled else 1)
               + (bias[r*n+t] if bias else 0) for t in range(n)]
        weights,logsum=probabilities(score)
        output.extend(sum(weights[t]*v[t*width+j] for t in range(n)) for j in range(width))
        lse.append(logsum);probs.append(weights)
    return output,lse,probs


def make_inputs(cid,test):
    p=test['params']; rng=random.Random(test['seed'])
    def vals(n): return [rng.randrange(-9,10)/8 for _ in range(n)]
    if cid=='amd055':
        m,n,d,v=p
        q,k,w=vals(m*d),vals(n*d),vals(n*v)
        out,_,_=attention(q,k,w,m,n,d,v)
        return q,k,w,out,[m,v]
    if cid=='amd056':
        m,n,d,v,tile,mask,has_bias=p
        q,k,w=vals(m*d),vals(n*d),vals(n*v)
        bias=vals(m*n) if has_bias else [0.]*(m*n)
        if test['pattern']=='masked':
            for r in range(m):
                for j in range(n):
                    if r%2==0 or j>=n//2: bias[r*n+j]=-math.inf
        out,lse,_=attention(q,k,w,m,n,d,v,bias,scaled=False)
        return q,k+w,bias,[a for r in range(m) for a in out[r*v:(r+1)*v]+[lse[r]]],[m,v+1]
    if cid=='amd057':
        rows,cols,stride,vector=p
        x=vals(rows*cols); physical=[float(test.get('suffix',10000))]*(rows*stride);out=[]
        for r in range(rows):
            row=x[r*cols:(r+1)*cols];physical[r*stride:r*stride+cols]=row
            scale=max(map(abs,row))/127 or 1
            out.extend([float(round(v/scale)) for v in row]+[scale])
        return physical,[0.],[0.],out,[rows,cols+1]
    if cid=='amd058':
        rows,cols,eps=p;x=vals(rows*cols)
        gamma=([1.]*cols if test['pattern']=='unit' else [bf16(0.75+rng.randrange(1,128)/128) for _ in range(cols)])
        out=[]
        for r in range(rows):
            row=x[r*cols:(r+1)*cols];inv=1/math.sqrt(sum(v*v for v in row)/cols+eps/65536)
            out.extend(f32(bf16(f32(v*inv))*g) for v,g in zip(row,gamma))
        return x,gamma,[0.],out,[rows,cols]
    if cid=='amd059':
        groups,m,n,k0,k1,tile,delta=p; a=[];b=[];c=vals(groups*m*n);out=[]
        for g in range(groups):
            k=(k0+(g%2)*delta)*k1;aa,bb=vals(m*k),vals(k*n);a+=aa;b+=bb
            out.extend(sum(aa[r*k+j]*bb[j*n+t] for j in range(k))+c[g*m*n+r*n+t]
                       for r in range(m) for t in range(n))
        return a,b,c,out,[groups,m,n]
    if cid=='amd060':
        rows,cols,tile=p;x,y,g=vals(rows*cols),vals(rows*cols),vals(cols);out=[]
        for r in range(rows):
            row=[x[r*cols+j]+y[r*cols+j] for j in range(cols)]
            inv=1/math.sqrt(sum(v*v for v in row)/cols+1/65536)
            quant=[int(round(max(-7,min(7,v*inv*g[j]))))&15 for j,v in enumerate(row)]
            if cols%2:quant.append(0)
            out.extend(quant[j]|(quant[j+1]<<4) for j in range(0,len(quant),2))
        return x,y,g,out,[rows,(cols+1)//2]
    if cid=='amd061':
        b,s,h,g,d,rs,hs=p; size=(b*s-1)*rs+(h*g-1)*hs+d
        logical=vals(b*s*h*g*d);x=[123.]*size; scales=vals(b*s*h*g)
        for row in range(b*s):
            for head in range(h*g):
                for j in range(d):x[row*rs+head*hs+j]=logical[(row*h*g+head)*d+j]
        out=[sum(logical[((batch*s+seq)*h*g+head*g+group)*d+j]*scales[(batch*s+seq)*h*g+head*g+group]
                 for group in range(g)) for batch in range(b) for head in range(h) for seq in range(s) for j in range(d)]
        return x,scales,[0.],out,[b,h,s,d]
    if cid=='amd062':
        rows,cols,_,_=p;x,g=vals(rows*cols),vals(cols);out=[]
        for r in range(rows):
            row=x[r*cols:(r+1)*cols];mean=sum(row)/cols
            variance=sum((v-mean)**2 for v in row)/cols
            out.extend((v-mean)*g[j]/math.sqrt(variance+1/16) for j,v in enumerate(row))
        return x,g,[0.],out,[rows,cols]
    if cid=='amd063':
        rows,cols,_=p;x=[rng.randrange(-5,6) for _ in range(rows*cols)];y=[rng.randrange(-3,4) for _ in range(cols)]
        return x,y,[0],[sum(x[r*cols+j]*y[j] for j in range(cols)) for r in range(rows)],[rows]
    if cid=='amd064':
        m,n,k,block,layout,backend=p;a,b=vals(m*k),vals(k*n);blocks=(k+block-1)//block
        scale=[(1+rng.randrange(7))/4 for _ in range(m*blocks)]
        z=[scale[r*blocks+q] for q in range(blocks) for r in range(m)] if layout else scale
        out=[sum(a[r*k+q]*scale[r*blocks+q//block]*b[q*n+j] for q in range(k)) for r in range(m) for j in range(n)]
        return a,b,z,out,[m,n]
    if cid=='amd065':
        m,n,d,stride=p;q,k,v=vals(m*d),vals(n*d),vals(n*d)
        out,_,_=attention(q,k,v,m,n,d,d)
        # y contains only logical keys; the runtime materializes their physical stride on GPU.
        return q+v,k,[0.],out,[m,d]
    if cid=='amd066':
        m,n,k,tile,splits=p; a,b=vals(m*k),vals(k*n);c=vals(m*n);mul=vals(m*n)
        padded=((k+tile-1)//tile+splits)*tile
        # Physical suffixes are accessible but not part of either logical matrix.
        aa=[17.]*(m*padded);bb=b+[19.]*((padded-k)*n)
        for r in range(m):aa[r*padded:r*padded+k]=a[r*k:(r+1)*k]
        out=[sum(a[r*k+q]*b[q*n+j] for q in range(k))*mul[r*n+j]+c[r*n+j] for r in range(m) for j in range(n)]
        return aa,bb,c+mul,out,[m,n]
    if cid=='amd067':
        routes,experts,tile=p
        ids=[rng.randrange(experts) for _ in range(routes)]
        if test['pattern']=='dropped':
            for i in range(0,routes,3):ids[i]=-1 if i%2 else experts
        counts=[ids.count(e) for e in range(experts)];starts=[];pos=0
        for count in counts:starts.append(pos);pos+=((count+tile-1)//tile)*tile
        seen=[0]*experts;mapping=[]
        for e in ids:
            if 0<=e<experts:mapping.append(starts[e]+seen[e]);seen[e]+=1
            else:mapping.append(-1)
        return ids,[0],[0],counts+[starts[e]+counts[e] for e in range(experts)]+mapping,[2*experts+routes]
    if cid=='amd068':
        segments,length,k,bits=p;x=[rng.randrange(256) for _ in range(segments*length)]
        out=[]
        for s in range(segments):
            ids=sorted(range(length),key=lambda i:(-x[s*length+i],i))[:k]
            out.extend(ids)
        return x,[0],[0],out,[segments,k]
    if cid=='amd069':
        m,n,d,v,ors,ocs,drs,dcs=p
        q,k,w=vals(m*d),vals(n*d),vals(n*v);do=vals(m*v)
        o,_,prob=attention(q,k,w,m,n,d,v)
        # Different physical views with the same logical O and dO.
        y=[31.]*max((m-1)*ors+(v-1)*ocs+1,(m-1)*drs+(v-1)*dcs+1)
        z=[29.]*len(y)
        for r in range(m):
            for j in range(v):y[r*ors+j*ocs]=o[r*v+j];z[r*drs+j*dcs]=do[r*v+j]
        ds=[]
        for r in range(m):
            dp=[sum(do[r*v+j]*w[t*v+j] for j in range(v)) for t in range(n)]
            dot=sum(prob[r][t]*dp[t] for t in range(n))
            ds.append([prob[r][t]*(dp[t]-dot)/math.sqrt(d) for t in range(n)])
        dq=[sum(ds[r][t]*k[t*d+j] for t in range(n)) for r in range(m) for j in range(d)]
        dk=[sum(ds[r][t]*q[r*d+j] for r in range(m)) for t in range(n) for j in range(d)]
        dv=[sum(prob[r][t]*do[r*v+j] for r in range(m)) for t in range(n) for j in range(v)]
        return q+k+w,y,z,dq+dk+dv,[len(dq)+len(dk)+len(dv)]
    if cid=='amd070':
        m,n,d,block,layout,padding=p; pages=(n+block-1)//block;physical_pages=pages+2
        pitch=block*d*(2 if layout else 1)+padding; voffset=block*d if layout else physical_pages*pitch
        storage=[13.]*(max(physical_pages*pitch,voffset+physical_pages*pitch));table=list(range(physical_pages));rng.shuffle(table);table=table[:pages]
        q,k,v=vals(m*d),vals(n*d),vals(n*d)
        for t in range(n):
            base=table[t//block]*pitch+(t%block)*d
            for j in range(d):storage[base+j]=k[t*d+j];storage[voffset+base+j]=v[t*d+j]
        out,_,_=attention(q,k,v,m,n,d,d)
        return q,storage,table,out,[m,d]
    if cid=='amd071':
        m,n,d,splits=p;q,k,v=vals(m*d),vals(n*d),vals(n*d)
        out,lse,_=attention(q,k,v,m,n,d,d)
        return q,k,v,[a for r in range(m) for a in out[r*d:(r+1)*d]+[lse[r]]],[m,d+1]
    if cid=='amd072':
        tokens,experts,topk,width=p
        x=vals(tokens*width);w=vals(experts*width)
        ids=[(t+j)%experts for t in range(tokens) for j in range(topk)]
        weights=[(j%3+1)/4 for t in range(tokens) for j in range(topk)]
        if test['pattern']=='zero_routes':
            for t in range(tokens):
                for j in range(1,topk,2):ids[t*topk+j]=ids[t*topk];weights[t*topk+j]=0
        out=[sum(weights[t*topk+j]*x[t*width+d]*w[ids[t*topk+j]*width+d] for j in range(topk))
             for t in range(tokens) for d in range(width)]
        return x,w,ids+weights,out,[tokens,width]
    raise ValueError(cid)
