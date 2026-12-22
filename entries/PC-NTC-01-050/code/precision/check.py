"""Finite, exact consistency tests for entries 013, 017, 023, 025, 036, 045 and 050. No asymptotic assertion is tested numerically."""
from math import gcd, lcm, comb, prod
from itertools import combinations
from collections import Counter, defaultdict
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without optimization")
X = 10**6
spf = list(range(X+1))
for p in range(2, 1001):
    if spf[p] == p:
        for u in range(p*p, X+1, p):
            if spf[u] == u:
                spf[u] = p

def factor(n):
    fs = []
    while n > 1:
        fs.append(spf[n])
        n //= fs[-1]
    return fs

def lam(S):
    return lcm(*(p-1 for p in S))

def prodsets(S):
    for j in range(len(S)+1):
        yield from combinations(S, j)

# All admissible maximal divisors, including ties, at two real cutoffs.
for bound in (100000, X):
    hits = []
    classes = defaultdict(set)
    totals = Counter()
    for n in range(3, bound+1, 2):
        if spf[n] == n:
            continue
        S = factor(n)
        if len(set(S)) != len(S) or (n-1) % lam(S):
            continue
        hits.append(n)
        num = 0
        for A in prodsets(S):
            d, H = prod(A), lam(A)
            if d*H > bound:
                continue
            rest = [p for p in S if p not in A]
            if any(d*p*lcm(H,p-1) <= bound for p in rest):
                continue
            num += 1
            m = n//d
            assert gcd(H,d)==1 and m % H == pow(d,-1,H)
            classes[d,H].add(m)
            if len(rest)>=3:
                assert bound < d*H**3
            if rest:
                assert (n//rest[-1]-1) % (rest[-1]-1) == 0
            for q in set(factor(H)):
                assert any(factor(p-1).count(q)==factor(H).count(q) for p in A)
            totals[len(rest)] += 1
        assert num
    assert all(d*H*len(ms) <= 2*bound for (d,H),ms in classes.items())
    assert len(hits)==(16 if bound==100000 else 43)
    print("Carmichael",bound,len(hits),"maximal divisors by remainder length",sorted(totals.items()))

# Even truncations in the sieve and insertion inequality for weighted partitions.
for j in range(51):
    for h in range(0, 52, 2):
        d = sum((-1)**r*comb(j,r) for r in range(h+1)) - int(j==0)
        assert 0 <= d <= comb(j,h+1)
for B in (F(1,2),F(1),F(7,3),F(11)):
    v = [1]
    for j in range(12):
        assert sum(n*B**k for k,n in enumerate(v)) <= prod(B+i for i in range(j))
        v = [0]+[v[k-1]+k*(v[k] if k<len(v) else 0) for k in range(1,len(v)+1)]
print("Bonferroni and weighted set partitions checked")

# Finite Fourier inversion for actual products modulo 17, using integer polynomials.
g, m = 3, 17
logs = {pow(g,i,m):i for i in range(16)}
assert len(logs)==16
pool = (2,3,5,7,11,13,19)
pairs = [(23,29),(31,37)]
for r in range(8):
    cnt = Counter((prod(A)*x*y)%m for A in combinations(pool,r) for x in pairs[0] for y in pairs[1])
    poly = [Counter() for _ in range(r+1)]
    poly[0][0]=1
    for p in pool:
        for k in range(r,0,-1):
            for j,n in poly[k-1].items():
                poly[k][(j+logs[p%m])%16]+=n
    c = poly[r]
    for pair in pairs:
        w=Counter()
        for q in pair:
            for j,n in c.items():
                w[(j+logs[q%m])%16]+=n
        c=w
    for u in logs:
        assert c[logs[u]]==cnt[u]
        # Exact 16th roots in F_257. Every count is < 257.
        root=pow(3,16,257)
        assert pow(root,8,257)==256
        total=0
        for i in range(16):
            def chi(v):
                return pow(root,i*logs[v%m],257)
            coef=[1]+[0]*r
            for p in pool:
                for k in range(r,0,-1):
                    coef[k]=(coef[k]+coef[k-1]*chi(p))%257
            total+=coef[r]*prod(chi(x)+chi(y) for x,y in pairs)*pow(chi(u),-1,257)
        assert cnt[u] == total*pow(16,-1,257)%257
    assert sum(cnt.values())==4*comb(len(pool),r)
print("8 fixed lengths and 16 targets checked by cyclic convolution")

# Preimage support for all integers in a finite segment.
for n in range(1,10001):
    f=Counter(factor(n))
    phi=prod(p**(j-1)*(p-1) for p,j in f.items())
    sig=prod((p**(j+1)-1)//(p-1) for p,j in f.items())
    c=lcm(*(p**(j-1)*(p-1)//(2 if p==2 and j>=3 else 1) for p,j in f.items()))
    F0=lam(f)
    assert phi%c==c%F0==0 and F0<=n
    for p,j in f.items():
        if j==1:
            assert F0%(p-1)==sig%(p+1)==0
print("four arithmetic functions checked through 10000")
