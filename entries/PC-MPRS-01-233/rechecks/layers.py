"""Finite local laws, including nontrivial progressions and degenerate forms."""
from math import gcd,lcm,prod
from fractions import Fraction as Q
from collections import Counter
from itertools import product

def valuation(n,r):
    if n==0:
        return 10**6 # larger than every truncation used below
    t=0
    while n%r==0:
        t+=1
        n//=r
    return t

def tail(u,v,M,a,r,j):
    g=gcd(u,v)
    U,W=u//g,v//g
    j-=valuation(g,r)
    if j<=0:
        return Q(1)
    if U*W%r==0:
        return Q(0)
    t=valuation(M,r)
    if t==0:
        return Q(1,(r-1)*r**(j-1))
    w=valuation(U*a+W,r)
    if w<t:
        return Q(int(j<=w))
    return Q(1,r**max(0,j-t))

def check(u,v,M,a,samples):
    caps=[(2,4),(3,2),(5,1),(7,1)]
    counts=Counter(tuple(min(j,valuation(u*p+v,r)) for r,j in caps) for p in samples)
    def law(r,j):
        T=[tail(u,v,M,a,r,i) for i in range(j+1)]+[Q(0)]
        return {i:T[i]-T[i+1] for i in range(j+1) if T[i]!=T[i+1]}
    factors=[law(r,j) for r,j in caps]
    assert len(counts)==prod(map(len,factors))
    for z,num in counts.items():
        assert num==len(samples)*prod(F[i] for F,i in zip(factors,z))

if __name__=="__main__":
    n=0
    for M in range(1,9):
        modulus=lcm(M,16*9*5*7)
        for a in range(1,M+1):
            if gcd(a,M)!=1:
                continue
            samples=[p for p in range(a,modulus+1,M) if gcd(p,modulus)==1]
            for u,v in product(range(1,5),range(-5,6)):
                check(u,v,M,a,samples)
                n+=1
    print("Progression and form cases",n)
    print("Joint truncation caps at 2, 3, 5, 7 are 4, 2, 1, 1")
