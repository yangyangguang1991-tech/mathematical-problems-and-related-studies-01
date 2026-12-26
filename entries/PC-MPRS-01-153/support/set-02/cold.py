"""Exact finite proof for the initial gap 4 when L=3 and m=2.
No imports outside Python's standard library. Integers only.
"""
from itertools import product
from collections import Counter
import json
if not __debug__: raise SystemExit("Do not use -O")
def masks():
    # For D/g normalized by subtracting the least point, the numerators
    # 2x+j-16i can be translated so as to give 2x+b+16(1-i)-(1-j).
    lim=1<<18
    edges=[]
    for b in (0,1,2):
        image=[0]*lim
        for x,i,j in product(range(18),range(2),range(2)):
            w=2*x+b+16*i-j
            if w%3==0:
                assert 0<=w//3<=17
                image[1<<x] |= 1<<(w//3)
        for mask in range(1,lim):
            v=mask&(-mask)
            image[mask]=image[v]|image[mask-v]
        for mask in range(1,lim,2):
            a=image[mask]
            assert a
            image[mask]=a//(a&-a)
        edges.append(image)
    left={s for s in range(1,lim,2) if not (s&(s>>1)&(s>>2))}
    histogram=[]
    while True:
        histogram.append(len(left))
        keep={s for s in left if any(arc[s] in left for arc in edges)}
        if keep==left: break
        left=keep
    assert left=={1}|{1|(1<<d) for d in range(1,18)}|{1+(1<<8)+(1<<16)}
    return left,histogram

def moves(k,x,a):
    """All moves on x=D/g modulo 3^n. Zero branch represented by None."""
    K=2**k
    for i,j in product((None,0,1),repeat=2):
        u=0 if i is None else a+i
        v=0 if j is None else a+j
        # The lower current residue is u; upper is v.
        if (K*u+x-v)%3: continue
        t=k+int(j is not None)-int(i is not None)
        B=(1 if j is None else 2)*x+v-2**t*u
        assert B%3==0
        yield t,B//3,i is not None and j is not None

def still_possible(k,x,a,n,prev,modulus,left):
    for t,y,_ in moves(k,x,a):
        if 3<=t<=5 and (t,y%modulus,a%modulus) not in prev:
            return False
    if k==4:
        S={x}
        for _ in range(n):
            S={y for v in S for t,y,hold in moves(4,v,a) if hold}
            low=min(S)
            assert max(S)-low<=17
            if sum(1<<(v-low) for v in S) not in left:
                return False
    return True

def check():
    left,histogram=masks()
    bad={(k,0,0) for k in (3,4,5)}
    counts=[]
    for n in range(1,8):
        q=3**(n-1)
        bad={(k,x+i*q,a+j*q) for k,x,a in bad
             for i,j in product(range(3),range(3))
             if (a+j*q)%3==1 and
             still_possible(k,x+i*q,a+j*q,n,bad,q,left)}
        d=Counter(k for k,x,a in bad)
        counts.append([d[k] for k in (3,4,5)])
    assert counts[-1][1]==0
    return dict(mask_sizes=histogram,candidates_by_depth=counts)
if __name__=='__main__':
    print(json.dumps(check(),indent=1))
