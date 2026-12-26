"""Lifting on the diagonal and four constant slices for odd exponents."""
from pathlib import Path
import sys
import itertools
import math
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"support"/"set-01"))
from sieve import mods,reduce_block,LEVELS

def residual(x,p,m):
    r,t,l=x
    if not m:
        on=(r+l)%2==1
        safe=((r+l-1)%12==0)&((r+l-1)%p==0)
        safe|=((r-l-1)%12==0)&((r-l-1)%p==0)
        safe|=((r-1)%12==0)&((r-1)%p==0)
        safe|=(r%12==0)&(r%p==0)
        safe|=(r%12==0)&((l%12==1)|(l%12==11))&((r-12)%p==0)
        safe|=(r%12==11)&((l%12==2)|(l%12==10))&((r-11)%p==0)
        safe|=(r%12==4)&((l%12==1)|(l%12==11))&((r-4)%p==0)
        return x[:,on&~safe]
    keep=np.zeros_like(r,dtype=np.bool_)
    for a,b,c in [(4,1,1),(6,2,3),(4,3,1),(6,4,1),(11,2,2)]:
        if m==b:
            keep|=(r%12==a)&(l%12==c)&((r-a)%p!=0)&(r%p!=0)
            if a==11:
                keep&=~((r%12==a)&((r+1)%p==0))
    return x[:,keep]

def two(p,m):
    prev=1
    cnt=0
    for d in LEVELS:
        n=p*d
        c=mods(n,prev)
        if d==1:
            r,l=np.indices((p,p),dtype=np.int64).reshape(2,-1)
            x=np.array([r,l if not m else np.full(r.size,m%p),l],dtype=np.int64)
            cnt+=x.shape[1]
            a=reduce_block(x,c)
        else:
            v=[]
            for i,j in itertools.product(range(0,n,prev),repeat=2):
                x=a+np.array([[i],[j if not m else 0],[j]],np.int64)
                cnt+=x.shape[1]
                if d==12:x=residual(x,p,m)
                x=reduce_block(x,c)
                if x.size:v.append(x)
            a=np.hstack(v)if v else np.empty((3,0),np.int64)
        prev=n
        if not a.size:break
    return a,cnt,d

def diagonal(i,j):
    return ([x for x in [i+j-1,i-j-1,i-1,i] if x%12==0]
            + [i-k for k,b in [(12,1),(12,11),(11,2),(11,10),(4,1),(4,11)]
               if (i-k)%12==0 and (j-b)%12==0])

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    from math import prod,isqrt
    for i,j in itertools.product(range(12),repeat=2):
        if (i+j)%2:
            assert len(diagonal(i,j))<=3
    PR=[p for p in range(11,398) if all(p%v for v in range(2,isqrt(p)+1))]
    assert prod(PR)>27*10**156
    ct=0
    for p in PR:
        a=[]
        for m in range(5):
            x,c,d=two(p,m)
            assert not x.size,(p,m,x.shape,x.T[:8])
            ct+=c
            a.append(d)
        print(p,*a,flush=True)
    print("Primes",len(PR),"product",prod(PR),"stage inputs",ct)
    found=[]
    for a in range(2,13):
        for t in range(1,a):
            for l in range(1,a+1):
                s=(8<<(2*a))+((1<<t)-1)**2-(4<<l)
                w=isqrt(s)
                if w*w==s:found.append((a,t,l,2*a+1-l,w))
    print(found)
    assert found==[(2,1,1,4,11),(4,2,3,6,45),(6,1,1,12,181),(6,2,2,11,181)]
if __name__=="__main__":
    main()
