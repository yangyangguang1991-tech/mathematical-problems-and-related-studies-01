"""Exact rational comparisons and enumeration of all unit triples."""
from fractions import Fraction as F
for k in range(1,10001):
    x=F(1,12*k)
    assert x-x*x/2+x**3/3 < x-F(1,360*k**3)
    assert x/(1-x)==F(1,12*k-1)
for N in range(1,100001):
    k=N//12+1
    assert 12*(k-1)<=N<12*k and F(1,12*k-1)<=F(1,N)
print("Rational bounds through k = 10000 and thresholds through N = 100000")
for e in range(1,9):
    m=2**e
    U=range(1,m,2)
    sums={p:set() for p in U}
    for x in U:
        for y in U:
            for z in U:
                sums[x*y*z%m].add((x+y+z)%m)
    for w in U:
        S=sums[w**3%m]
        assert S=={w*t%m for t in sums[1]}
        assert len(S)==2**(e+1)//12+1==(2**(e-1)+2)//3
    print("Exponent",e,"products",m//2,"sums per product",len(S))
