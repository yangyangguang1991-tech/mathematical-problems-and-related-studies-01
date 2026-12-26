"""Bernoulli denominators, Carmichael indices and finite sampling identities."""
from math import gcd,lcm,prod,isqrt
from fractions import Fraction as F
from itertools import combinations

def trial_primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]

N=12000
p=trial_primes(N+1)
D=[1]*(N+1)
L=[1]*(N+1)
for q in p:
    for n in range(q-1,N+1,q-1):
        D[n]*=q
        L[n]=lcm(L[n],q-1)
first={}
for n in range(2,N+1,2):
    assert D[L[n]]==D[n] and n%L[n]==0
    assert first.setdefault(D[n],n)==L[n]
    assert D[n]%12==6
print("Even indices",N//2,"distinct denominators",len(first))
# Independent von Staudt check by the exact Bernoulli recurrence.
from math import comb
values=[F(1)]
for n in range(1,101):
    z=-sum(comb(n+1,j)*values[j] for j in range(n))/(n+1)
    values.append(z)
    assert n%2 or z.denominator==D[n]
print("Direct Bernoulli denominators through",n)
for n in range(2,61,2):
    for v in range(1,N//n+1):
        new=[q for q in p if D[n*v]%q==0 and D[n]%q]
        for q in new:
            s=gcd(n,q-1)
            assert s%2==0 and (q-1)//s>1 and v%((q-1)//s)==0
print("Shifted divisors checked")
# The proof only needs this inequality at squarefree denominators.
for m,n in first.items():
    fs=[q for q in p if n%(q-1)==0]
    phi=prod(q-1 for q in fs)
    for M in [2,6,30,210,2310]:
        assert phi*M>=n*prod(gcd(q-1,M) for q in fs)
print("Shared-factor inequality checked")
# Enumerate deletion patterns with rational substitutes for the weights.
primes=[2,3,5,7,11,13]
checks=0
for a,b in [(1,1),(1,-30),(3,7),(4,-101)]:
    good=[q for q in primes if a*b%q]
    for d in sorted(first)[:80]:
        m=abs(a*d+b)
        if not m:
            continue
        sign=1 if a*d+b>0 else -1
        weight=F()
        for k in range(len(good)+1):
            for J in combinations(good,k):
                if all((m-sign*b)%q for q in J):
                    weight+=prod(F(q-1,q) if q in J else F(1,q) for q in good)
        assert weight==prod(F(1,q) for q in good if d%q==0)
        checks+=1
print("Exact random sieve expectations",checks)
