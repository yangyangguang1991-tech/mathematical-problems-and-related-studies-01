"""Local product, coefficient extraction and isolated range checks."""
from math import gcd,lcm,prod,isqrt
from fractions import Fraction as Q
from itertools import combinations,permutations
from collections import Counter

def factors(n):
    r=2
    while r*r<=n:
        if n%r==0:
            e=0
            while n%r==0:
                n//=r
                e+=1
            yield r,e
        r+=1
    if n>1:yield n,1

def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def F(n):
    return prod(p**e for p,e in factors(n) if n%(p-1)==0)

def index(n):
    return lcm(n,*(p-1 for p,e in factors(n)))

def finite(Y):
    N=lcm(*range(1,Y+1))
    # Enumerate divisors by testing all candidates. Compute the Euler product
    # by counting allowed units separately for each modulus.
    primes=[p for p in range(2,Y+1) if prime(p)]
    large=[d for d in range(Y,N+1) if N%d==0 and prime(d+1)]
    pairs=[]
    for D in range(2,N+1,2):
        if N%D:continue
        prob=cost=Q(1)
        for p in primes:
            h=p
            while D%h==0:h*=p
            units=sum(gcd(i,h)==1 for i in range(1,h+1))
            prob*=Q(units-1,units)
            if h<=Y:cost*=Q(units-1,units)
        for d in large:
            if D%d==0:prob*=Q(d-1,d)
        pairs.append((prob,D,cost))
    peak=max(b for b,D,a in pairs)
    opts=[D for b,D,a in pairs if b==peak]
    best=Q(0)
    # For each permitted upper limit on exp(-A), keep the best attainable b.
    levels=0
    for c in sorted(set(t[2] for t in pairs)):
        value=max(b for b,D,a in pairs if a<=c)
        assert best<=value<=c
        if best<value:levels+=1
        best=value
    assert best==peak
    if Y==13:assert opts==[120120] and N==360360
    print("Y, N, candidates, strict rises, optimizers",Y,N,len(pairs),levels,opts)

def coeff():
    # Extract the squarefree coefficient by tensor-product interpolation.
    slots=3
    primes=[2,3,5,7,11]
    weights=[[((i+2)*p+i)%7 for p in primes] for i in range(slots)]
    def value(t):
        return prod(1-sum(weights[i][j]*t[i] for i in range(slots)) for j in range(len(primes)))
    # Work modulo a small prime for the dense grid calculation.
    P=101
    grid=list(range(len(primes)+1))
    C=[]
    for z in grid:
        def lags(k):
            return prod(-v for v in grid if v!=z and v!=k)
        C.append(sum(lags(k) for k in grid if k!=z)*pow(prod(z-v for v in grid if v!=z),-1,P)%P)
    from itertools import product
    lhs=sum(value(t)*prod(C[i] for i in t) for t in product(grid,repeat=slots))%P
    rhs=sum(prod(weights[i][j] for i,j in enumerate(perm))
            for perm in permutations(range(len(primes)),slots))*(-1)**slots%P
    assert lhs==rhs
    print("Three overlapping slots, coefficient modulo 101",lhs)

if __name__=="__main__":
    for Y in [5,7,9,11,13]:finite(Y)
    c=Counter()
    for n in range(2,10001,2):
        d=index(n)
        if F(d)==n:c[len(list(factors(n)))]+=1
        assert F(index(F(n)))==F(n)
    assert sum(c.values())==1237
    assert F(index(1034))!=1034 and F(index(42))==42
    print("Valid layers through 10000",sorted(c.items()))
    coeff()
