"""Finite exact checks for the weighted sieve, fibers and divisor strata."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, comb, prod
from collections import Counter
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Use Python with assertions enabled.")


def subsets(seq):
    return [z for k in range(len(seq)+1) for z in combinations(seq,k)]


def selberg():
    cases = 0
    atoms = [3,5,7,11,13,17]
    for excluded, cutoff, limit in product((1,5,21), (30,115,500), (1,2,4)):
        qs = [q for q in atoms if excluded%q]
        g = {q:(1-F(1,q-1) if q%4==1 else F(1))/(q-1) for q in qs}
        ds = {prod(S):S for S in subsets(qs) if prod(S)<=cutoff and len(S)<=limit}
        mu = {d:(-1)**len(S) for d,S in ds.items()}
        h = {d:prod((g[q]/(1-g[q]) for q in S),start=F(1)) for d,S in ds.items()}
        def density(d):
            return prod((g[q] for q in qs if d%q==0),start=F(1))
        G = sum(h.values())
        lam = {d:mu[d]*sum(h[j] for j in ds if j%d==0)/(G*density(d)) for d in ds}
        assert lam[1]==1 and max(map(abs,lam.values()))==1
        qform = sum(lam[d]*lam[j]*density(lcm(d,j)) for d in ds for j in ds)
        assert qform==1/G
        for r in ds:
            assert sum(lam[d]*density(d) for d in ds if d%r==0)==mu[r]*h[r]/G
        counts = Counter(lcm(d,j) for d in ds for j in ds)
        assert all(v <= 3**(2*limit) for v in counts.values())
        cases += 1
    print("Restricted Selberg forms",cases)
    tests = 0
    for x,y,z in product(range(1,5),range(4),range(3)):
        qs = (2,3,5)
        caps = (x,y,z)
        den = prod(sum(F(1,q)**j for j in range(e+1)) for q,e in zip(qs,caps))
        mass = sum(F(1,prod(q**j for q,j in zip(qs,powers)))
                   for powers in product(*(range(j+1) for j in caps)) if powers[0]>0)
        assert mass*2<=den
        assert mass/den == (1-F(1,2)**x)/(2-F(1,2)**x)
        tests += 1
    print("Exponent cap and parity checks",tests)


def allocations():
    tests = 0
    for n in range(1,21):
        for j in range(17):
            if n<=5 and j<=6:
                assert sum(1 for t in product(range(j+1),repeat=n) if sum(t)==j)==comb(n+j-1,j)
            for den in (2,3,7,13):
                r = F(1,den)
                k = (n-1)//(den-1)
                assert comb(n+j-1,j)*r**j <= comb(n+k-1,k)*r**k
                assert (1-r)**(-n) <= 2*max(1,(1-r)**(-n)-1)
                tests += 1
    print("Checks of exponent maxima and optional primes",tests)


@lru_cache(maxsize=None)
def factors(n):
    v = []
    d = 2
    while d*d<=n:
        if n%d==0:
            n //= d
            v.append(d)
        else:
            d += 1 if d==2 else 2
    if n>1:
        v.append(n)
    return tuple(v)


def four(n):
    f = Counter(factors(n))
    phi = prod(p**(j-1)*(p-1) for p,j in f.items())
    sig = prod((p**(j+1)-1)//(p-1) for p,j in f.items())
    lam = lcm(*(p**(j-1)*(p-1)//(2 if p==2 and j>=3 else 1) for p,j in f.items()))
    return lam, lcm(*(p-1 for p in f)), phi, sig


def fibers():
    counts = [Counter() for i in range(4)]
    for n in range(1,30001):
        single = [p for p,e in Counter(factors(n)).items() if e==1 and p>=11]
        g = prod(single)
        b = n//g
        for i,(h,t) in enumerate(zip(four(n),four(b))):
            counts[i][h] += 1
            vals = [p+(1 if i==3 else -1) for p in single]
            if i>=2:
                assert h==t*prod(vals)
                assert Counter(factors(h//t))==sum((Counter(factors(v)) for v in vals),Counter())
            else:
                assert h==lcm(t,*vals)
                assert set(factors(h))-set(factors(t)) <= set(factors(prod(vals)))
    print("Observed maxima through 30000 in the order lambda, F, phi, sigma",
          [max(a.values()) for a in counts])


def strata():
    X = 300000
    marks = bytearray(X+1)
    candidates = [True]*(X+1)
    for p in range(2,X+1):
        if marks[p]:
            continue
        for j in range(2*p,X+1,p):
            marks[j] = 1
            if j%(p*p)==0 or (j-1)%(p-1)!=0:
                candidates[j] = False
    hits = [v for v in range(3,X+1,2) if marks[v] and candidates[v]]
    for v in hits:
        assert (v-1)%four(v)[0]==0
    assert hits==[v for v in range(3,X+1,2) if marks[v] and
                  len(factors(v))==len(set(factors(v))) and (v-1)%four(v)[0]==0]
    groups = Counter()
    ties = 0
    for v in hits:
        ds = [prod(T) for T in subsets(factors(v)) if prod(T)*four(prod(T))[0]<=X]
        maximal = [d for d in ds if all(e==d or e%d for e in ds)]
        ties += int(len(maximal)>1)
        d = min(maximal)
        H = four(d)[0]
        m = v//d
        assert (d*m-1)%H==0 and gcd(d,m)==1
        assert all(X < d*p*lcm(H,p-1) < d*H*p*p for p in factors(m))
        if X>d*H**3:
            assert len(factors(m))<=2
        groups[len(set(factors(H))),len(factors(d)),len(factors(m))] += 1
    for u in (F(1,3),F(1),F(5)):
        assert sum(u**len(factors(v)) for v in hits) == sum(total*u**j*u**k
                  for (i,j,k),total in groups.items())
    print("Carmichael numbers through 300000, ties and occupied triples",
          len(hits),ties,len(groups))


if __name__=="__main__":
    selberg()
    allocations()
    fibers()
    strata()
