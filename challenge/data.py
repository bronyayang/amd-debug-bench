"""Independent scalar CPU references on the actual quantized physical inputs."""
import math
import random
from native_data import f16, bf16, f32, tensor, output


def make_inputs(cid, test):
    p=test['params']; rng=random.Random(test['seed'])
    zero=test.get('pattern')=='zero'
    def values(n,cast):
        return [cast(0 if zero else rng.uniform(-1.1,1.1)) for _ in range(n)]
    def physical(rows,cols,stride,cast):
        logical=values(rows*cols,cast)
        storage=[cast(test.get('padding_value',17.5))]*(rows*stride)
        for r in range(rows): storage[r*stride:r*stride+cols]=logical[r*cols:(r+1)*cols]
        return logical,storage
    if cid in ('ch001','ch002','ch003'):
        m,n,d,v,qs,ks,vs,causal,window,start=p
        q,qstore=physical(m,d,qs,f16);k,kstore=physical(n,d,ks,f16);vv,vstore=physical(n,v,vs,f16)
        expected=[];lse=[]
        for r in range(m):
            valid=[t for t in range(n) if not causal or (t<=start+r and (not window or t>start+r-window))]
            if not valid:
                expected.extend([0.]*v);lse.append(-math.inf);continue
            scores=[sum(q[r*d+j]*k[t*d+j] for j in range(d))/math.sqrt(d) for t in valid]
            peak=max(scores);weights=[math.exp(s-peak) for s in scores];total=sum(weights)
            prob=[f16(w/total) for w in weights]
            expected.extend(f16(sum(prob[i]*vv[t*v+j] for i,t in enumerate(valid))) for j in range(v))
            lse.append(f32(peak+math.log(total)))
        offset=(m*v*2+3)//4*4
        return dict(inputs=dict(x=tensor('float16',qstore),y=tensor('float16',kstore),z=tensor('float16',vstore)),
            outputs=[output('attention','float16',expected,[m,v],tolerance=(.001,.002)),
                     output('lse','float32',lse,[m],offset,(.0002,.0001))],output_bytes=offset+m*4)
    if cid in ('ch004','ch005','ch006'):
        groups,m,n,base,delta,tile,splits,ta,tb,pad,a4,b4=p
        astore=[];bstore=[];result=[];res=values(groups*m*n,f32)
        for g in range(groups):
            k=base+(g%2)*delta
            a=values(m*k,bf16);b=values(k*n,bf16)
            ar,ac=(k,m) if ta else (m,k);br,bc=(n,k) if tb else (k,n)
            aa=[bf16(23.5)]*(ar*(ac+pad));bb=[bf16(-19.5)]*(br*(bc+pad))
            for r in range(m):
                for j in range(k): aa[j*(ac+pad)+r if ta else r*(ac+pad)+j]=a[r*k+j]
            for j in range(k):
                for c in range(n): bb[c*(bc+pad)+j if tb else j*(bc+pad)+c]=b[j*n+c]
            astore.extend(aa);bstore.extend(bb)
            result.extend(f32(a4/4*sum(a[r*k+j]*b[j*n+c] for j in range(k))+b4/4*res[(g*m+r)*n+c])
                          for r in range(m) for c in range(n))
        return dict(inputs=dict(x=tensor('bfloat16',astore),y=tensor('bfloat16',bstore),z=tensor('float32',res)),
            outputs=[output('gemm','float32',result,[groups,m,n],tolerance=(.0005,.0002))],output_bytes=groups*m*n*4)
    if cid in ('ch007','ch008','ch009'):
        rows,cols,stride,kind,eps=p
        cast,dtype=(bf16,'bfloat16') if kind else (f16,'float16')
        x,xstore=physical(rows,cols,stride,cast);y,ystore=physical(rows,cols,stride,cast)
        gamma=[f32(1+rng.uniform(-.25,.25)) for _ in range(cols)]
        beta=values(cols,f32);quant=[];norm=[];scales=[]
        for r in range(rows):
            u=[f32(x[r*cols+c]+y[r*cols+c]) for c in range(cols)]
            mean=sum(u)/cols;variance=sum((v-mean)**2 for v in u)/cols
            h=[f16((u[c]-mean)/math.sqrt(variance+eps*.000001)*gamma[c]+beta[c]) for c in range(cols)]
            scale=f32(max(map(abs,h))/127) or 1.
            norm.extend(h);scales.append(scale)
            quant.extend(max(-127,min(127,round(f32(v/scale)))) for v in h)
        offset=(rows*cols+3)//4*4
        return dict(inputs=dict(x=tensor(dtype,xstore),y=tensor(dtype,ystore),z=tensor('float32',gamma+beta)),
            outputs=[output('quantized','int8',quant,[rows,cols],tolerance=(1,0)),
                     output('scales','float32',scales,[rows],offset,(.00003,.0002)),
                     output('normalized','float16',norm,[rows,cols],offset+rows*4,(.002,.002))],
            output_bytes=offset+rows*4+rows*cols*2)
    raise ValueError(cid)
