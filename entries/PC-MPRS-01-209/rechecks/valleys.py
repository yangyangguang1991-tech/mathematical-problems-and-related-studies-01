"""Enumerate marked bargraphs and compare with the bivariate sequence construction."""
from collections import Counter
from itertools import groupby
from decimal import Decimal, localcontext

def classify(c):
    a = [h for h,_ in groupby(c)]
    valleys = [b for u,b,v in zip(a,a[1:],a[2:]) if b < min(u,v)]
    return valleys == sorted(valleys), valleys.count(1), not valleys

def compositions(n):
    if not n:
        yield ()
    for h in range(1,n+1):
        for c in compositions(n-h):
            yield (h,)+c

def mark(N):
    direct, zero, block, end, pad = [Counter() for i in range(5)]
    pad[0,0,0] = 1
    for n in range(1,N+1):
        zero[n,n,0] = 1
        pad[n,n,0] = 1
        for c in compositions(n):
            ok,v,stack = classify(c)
            if ok:
                direct[n,len(c),v] += 1
                if n+len(c)<=N:
                    end[n+len(c),len(c),0]+=1
            if stack and n+len(c)<=N:
                block[n+len(c),len(c),0]+=1
    def multiply(a,b):
        out = Counter()
        for (n,l,k),f in a.items():
            for (m,r,v),g in b.items():
                if n+m<=N:
                    out[n+m,l+r,k+v]+=f*g
        return out
    poly = multiply(zero,block)
    atoms = Counter({(n,l,1):w for (n,l,_),w in poly.items()})
    assert [atoms[3,2,1],atoms[4,2,1],atoms[4,3,1]] == [1,1,1]
    term = multiply(pad,multiply(pad,end))
    got = zero.copy()
    while term:
        got.update(term)
        term = multiply(term,atoms)
    assert got == direct
    print("marked coefficients",len(got),"total",sum(got.values()),"area",N)

def pole(j):
    # A numerical illustration of the large-index formula. This is not an enclosure.
    with localcontext() as ctx:
        ctx.prec=32
        lo,hi=Decimal(0),Decimal(1)
        for _ in range(78):
            z=(lo+hi)/2
            a=z**(j+1)
            s=Decimal(0)
            q=Decimal(1)
            t=a*z
            while t>Decimal('1e-26'):
                s+=q*t/(1-t)
                if s*a>=1-a:
                    break
                q/=(1-t)**2
                t*=z
            if s*a>=1-a:
                hi=z
            else:
                lo=z
        print("example",j,format(lo,'.12f'))

if __name__=='__main__':
    mark(16)
    for j in (0,1,4,9,24,49):
        pole(j)
