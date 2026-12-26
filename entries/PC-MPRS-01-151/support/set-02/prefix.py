"""Exact prefix test for 2**j - 1. No third-party dependencies."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from math import comb
from hashlib import sha256
import argparse, json


def templates(j):
    # The pair at each rank gives the positions along X, X+1, numbered from 0.
    W=[
        ((j,0),),
        ((j-1,0),(2*j-1,j-1)),
        ((0,1),(2*j,j)),
        ((j-1,0),(2*j-2,j-1),(3*j-2,2*j-2)),
        ((0,1),(2*j-1,j),(3*j-1,2*j-1)),
        ((0,1),(j,j+1),(3*j,2*j)),
        ((0,j),(1,j+2),(3*j+1,2*j+1)),
        ((j-1,0),(2*j-2,j-1),(3*j-3,2*j-2),(4*j-3,3*j-3)),
        ((0,1),(2*j-1,j),(3*j-2,2*j-1),(4*j-2,3*j-2)),
        ((0,1),(j,j+1),(3*j-1,2*j),(4*j-1,3*j-1)),
        ((2*j,0),(2*j+1,j),(3*j,4*j)),
        ((0,1),(j,j+1),(2*j,2*j+1),(4*j,3*j)),
        ((0,j),(1,j+2),(3*j,2*j+1),(4*j,3*j)),
        ((0,1),(j,2*j),(j+1,2*j+2),(4*j+1,3*j+1)),
        ((0,j),(1,j+1),(j+1,2*j+2),(4*j+1,3*j+1)),
        ((0,j),(1,j+2),(2*j+1,2*j+2),(4*j+1,3*j+1)),
        ((0,j),(1,2*j+1),(j+2,2*j+3),(4*j+2,3*j+2)),
    ]
    W += [((0,1),(d,d),(j,2*j+1),(4*j,3*j)) for d in range(2,j)]
    W += [((j+d,0),(2*j,j),(2*j+d+1,j+d),(3*j+d,4*j+d))
          for d in range(1,j-4)]
    return W


def exhaust(j):
    T=1<<j
    q=T-1
    H=1<<(4*j-4)
    U=H*T
    visits=[0]*6
    hits=[]
    rejected=[]
    path=[]
    def descend(i,s,x,y):
        # x and y are the two previous powers (sentinels 0 if i=0).
        # For i>0 the size, order, divisibility and short-side tests
        # have already been applied by the parent.
        visits[i]+=1
        if not s:
            assert x!=y
            hits.append(tuple(path))
            return
        if i==5:
            # If e.g. x >= H, the final y is < H, so every later
            # difference is strictly positive. A negative s is impossible.
            assert (x>=H and s<0) or (y>=H and s>0), (s,path)
            rejected.append([tuple(path),s])
            return
        v=s&-s
        if v<=min(x,y):
            return
        p=q*s
        # Equal powers. The valuation of s does not change.
        if -H<p<H:
            a=(max(x,y)<<1) or 1
            while a<v and a<H:
                z=a.bit_length()-1
                path.append((z,z))
                descend(i+1,p,a,a)
                path.pop()
                a<<=1
        # Unequal powers. Smaller power forced to v, and |p+v-a|<H
        # in the orientation having larger first power a.
        if v>=H:
            return
        w=v.bit_length()-1
        for rev,d,large,small in ((False,p+v,x,y),(True,-p+v,y,x)):
            if v<=small:
                continue
            lower=max(v,large,d-H)
            upper=min(U,d+H)
            if upper<=lower:
                continue
            a=1<<lower.bit_length()
            while a<upper:
                z=a.bit_length()-1
                if rev:
                    path.append((w,z))
                    descend(i+1,a-d,v,a)
                else:
                    path.append((z,w))
                    descend(i+1,d-a,a,v)
                path.pop()
                a<<=1
    descend(0,1,0,0)
    return visits,sorted(hits),rejected


def counts(j):
    a=[j+1,2*j,2*j+1,3*j-1,3*j,3*j+1,3*j+2,4*j-2,4*j-1,4*j]
    a += [4*j+1]*(j+1)+[4*j+2]*4+[4*j+3]*2+list(range(4*j+4,5*j-3))
    return Counter(a)


def check(j):
    visits,hits,rejected=exhaust(j)
    assert hits==sorted(templates(j)) and len(hits)==len(set(hits))==2*j+10
    distribution=Counter(max(p[-1])+1 for p in hits)
    assert distribution==counts(j)
    T=1<<j
    N=5*j-4
    total=Fraction(sum(1<<(N-n) for n in distribution.elements()),1<<N)
    val=Fraction(1,2*T)+Fraction(3,2*T**2)+Fraction(15,4*T**3)+Fraction(4*j+71,8*T**4)-Fraction(16,T**5)
    assert total==val
    return dict(j=j,visits=visits,total=str(total),by_k=sorted(Counter(map(len,hits)).items()),
                by_n=sorted(distribution.items()),rejected=rejected,hits=hits)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Use Python without -O')
    p=argparse.ArgumentParser()
    p.add_argument('j',type=int,nargs='?',default=74)
    print(json.dumps(check(p.parse_args().j),indent=2))
