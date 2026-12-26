"""Earliest periodic indices, the original comparison and a local table writer."""
import argparse
from collections import Counter
from pathlib import Path
from math import isqrt

def primes(n):
    return [x for x in range(2,n+1) if all(x%k for k in range(2,isqrt(x)+1))]


def lists(M):
    # Index all n with p-adic valuation high enough to leave a nonzero
    # discrepancy at a multiple of p. Work directly from the powers n^n.
    old=[1]*(M+1)
    first=old[:]
    for p in primes(M.bit_length()):
        for n in range(p,M.bit_length()+1,p):
            q=p**(n+1)
            if q>M:
                break
            for m in range(q,M+1,q):
                old[m]=max(old[m],n+1)
            z=n**n
            factor=p
            while z%p==0:
                z//=p
                factor*=p
            for m in range(factor,M+1,factor):
                first[m]=max(first[m],n+1)
    return old,first


def read(path):
    rows=[list(map(int,l.split())) for l in Path(path).read_text(encoding="utf-8-sig").splitlines()
          if l.strip() and not l.lstrip().startswith("#")]
    assert all(len(row)==2 and row[0]==i for i,row in enumerate(rows,1))
    return [x for i,x in rows]


def differences(M):
    # Integer implementation of the mixed finite differences in (3).
    old,first=lists(M)
    f=[int(a>b) for a,b in zip(old,first)]
    g=f[:]
    for n in range(1,M+1):
        if g[n]:
            t=n
            for p in primes(n.bit_length()):
                e=0
                while t%p==0:
                    t//=p
                    e+=1
                assert not e or (e>=p+1 and e%p==1)
            assert t==1
            for j in range(2*n,M+1,n):
                g[j]-=g[n]
    assert sum(f)==sum(g[j]*(M//j) for j in range(1,M+1))
    print("Nonzero differences through",M,sum(x!=0 for x in g))


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--original")
    ap.add_argument("--nonperiodic")
    ap.add_argument("--write",help="Write 5000 corrected rows to a new file")
    opt=ap.parse_args()
    old,first=lists(73608)
    diff=Counter((a,b) for a,b in zip(old[1:5001],first[1:5001]) if a!=b)
    assert diff=={(5,3):116,(9,7):7,(5,4):1}
    print("Changes through 5000",sorted(diff.items()))
    test=[m for m,v in enumerate(first) if v>1]
    assert len(test)==10000 and test[-1]==73608
    print("Nonperiodic starts through 73608",len(test))
    differences(50000)
    if opt.original:
        assert read(opt.original)==old[1:5001]
    if opt.nonperiodic:
        assert read(opt.nonperiodic)==test
    if opt.write:
        with open(opt.write,"x",encoding="ascii",newline="\n") as f:
            for i,v in enumerate(first[1:5001],1):
                print(i,v,file=f)
