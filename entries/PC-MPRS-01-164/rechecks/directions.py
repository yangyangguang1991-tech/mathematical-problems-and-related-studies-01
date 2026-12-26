"""Exact finite calculations for the two supplements on short translations."""
from fractions import Fraction as Q
from collections import Counter
from functools import lru_cache
from math import gcd

def one(L,m,x):
    if x%L==0:
        return x//L,0
    return (m*x+L-1)//L,1

def normalize(m,rows):
    k,x=min(rows)
    return tuple(sorted((a-k,b-m**(a-k)*x) for a,b in rows))

def digits(L,m,state):
    out=Counter()
    for j in range(L):
        row=[]
        for k,x in state:
            y,t=one(L,m,x+j*m**k)
            row.append((k+t,y))
        if len(set(row))==3:
            out[normalize(m,row)]+=1
    return out

def truncate(L,m,n,raw=0):
    assert 2*m<L and gcd(L,m)==1
    init=((0,0),(1,0),(1,1))
    seq=Counter({init:1})
    cache={}
    score=0
    den=1
    for i in range(1,n):
        term=0
        nxt=Counter()
        for state,v in seq.items():
            (a,x),(b,y),(c,z)=state
            assert a==x==0 and c>0
            if b==c:
                assert z-y==1
                term+=v
            if a==b:
                assert y-x==1
                term-=v
            if state not in cache:
                cache[state]=digits(L,m,state)
            for t,count in cache[state].items():
                nxt[t]+=count*v
        score=(score+term)*L
        seq=nxt
        den*=L
        if i<=raw:
            alt=Counter()
            for z in range(den):
                row=[(0,z),(1,m*z),(1,m*z+1)]
                for _ in range(i):
                    after=[]
                    for k,x in row:
                        y,add=one(L,m,x)
                        after.append((k+add,y))
                    row=after
                if len(set(row))==3:
                    alt[normalize(m,row)]+=1
            assert alt==seq
        if i==1:
            assert sum(seq.values())==m
    b=Q(L-m,L*(L-m-1)+1)
    center=Q(-1,L)+Q(score,den*L*L)
    err=Q(sum(seq.values()),den*L*(L-m-1))
    lo=(1+(center-err)/b)/2
    hi=(1+(center+err)/b)/2
    a=10**12
    def outward(x):
        return str(x//a)+"."+str(x%a).zfill(12)
    res=(outward(lo*a//1),outward(-((-hi*a)//1)))
    print("Interval",L,m,n," ".join(res),"terminal states",len(seq),flush=True)
    print("Exact",lo,hi)
    return res

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    for L,m,n,r,lo,hi in [
      (5,2,14,5,'0.201406245150','0.240544241979'),
      (7,3,11,4,'0.168241135712','0.191562354793'),
      (11,2,12,4,'0.091928182410','0.098139809545'),
      (101,2,11,2,'0.009903235693','0.009996760150')]:
        assert truncate(L,m,n,r)==(lo,hi)

if __name__=="__main__":
    main()
