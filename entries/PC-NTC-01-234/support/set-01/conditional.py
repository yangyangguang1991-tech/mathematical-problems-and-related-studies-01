"""Upper bound for c_6 from a finite set of primes q <= L. Python >= 3.9."""
import json, sys
from math import isqrt, prod
from itertools import compress
from bisect import bisect_right

def primes(n):
    a = bytearray([1])*(n+1)
    a[:2] = b'\x00\x00'
    for r in range(2, isqrt(n)+1):
        if a[r]:
            a[r*r::r] = bytes((n-r*r)//r+1)
    return a

def upper(L, m, scale=10**20):
    # q=2*s*R+1 where R is squarefree on the first m eligible primes
    isprime=primes(L)
    stop=(L-1)//2
    prime_list=compress(range(5,stop+1,2),isprime[5:stop+1:2])
    H=[]
    outside=[]
    z=scale
    sg=0
    for r in prime_list:
        if isprime[2*r+1]:
            z-=z//(r-1)
            sg+=1
        elif len(H)<m:
            H.append(r)
        else:
            outside.append(r)
    assert len(H)==m
    n=1<<m
    valid=bytearray([1])*n
    ban={}
    def visit(idx, mask, R):
        if mask and isprime[2*R+1]:
            valid[mask]=0
            return
        if mask:
            u=bisect_right(outside,stop//R)
            b=[s for s in outside[:u] if isprime[2*R*s+1]]
            if b: ban[mask]=b
        for j in range(idx,m):
            r=H[j]
            if r*R>stop: break
            visit(j+1,mask|(1<<j),R*r)
    visit(0,0,1)
    for j in range(m):
        bit=1<<j
        for a in range(n):
            if a&bit and not valid[a^bit]: valid[a]=0
    numerator=0
    denominator=4*scale*prod(r-1 for r in H)
    uses=0
    for A in range(n):
        if not valid[A]: continue
        excluded=set()
        mask=A
        while mask:
            if mask in ban: excluded.update(ban[mask])
            mask=(mask-1)&A
        w=z
        uses+=len(excluded)
        for s in sorted(excluded):
            w-=w//(s-1)
        numerator+=w*prod(r-2 for j,r in enumerate(H) if not (A>>j)&1)
    ceil=(scale*numerator+denominator-1)//denominator
    return dict(q_max=L,m=m,anchors=H,scale=scale,sg=sg,viable=sum(valid),
                updates=uses,numerator=numerator,denominator=denominator,
                upper_scaled=ceil)
if __name__=='__main__':
    print(json.dumps(upper(*map(int,sys.argv[1:])),indent=2))
