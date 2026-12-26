"""Finite checks for entries 021, 027, 029, 030, 040 and 042. Run with Python 3.11+ without -O."""
from itertools import combinations, product
from math import comb, gcd, isqrt, prod
from collections import Counter
from fractions import Fraction as F
if not __debug__:
    raise SystemExit("Please run without -O.")

def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))

def factors(n):
    q = 2
    while q*q <= n:
        while n % q == 0:
            yield q
            n //= q
        q += 1
    if n > 1:
        yield n

# The exact number of divisors in the union of unit classes.
Q = (59, 67, 71, 79, 83, 89, 97, 101, 103)
assert all(prime(q) and 52 < q <= 104 for q in Q)
s = len(Q)
h = s//3
D = [prod(a) for a in combinations(Q,s-h)]
for j in range(s+1):
    assert sum(gcd(d,prod(Q[:j]))==1 for d in D)==comb(s-j,s-h)
print("PC-MPRS-01-029 unit mass:", s+1, "support sizes")

# Exact strict parameter margins. No asymptotic theorem is inferred.
for e in [F(1,10**i) for i in range(2,10)]:
    t=(1-5*e)/8
    b=(1-2*e)/8
    a=(1-e)/8
    r=(1-6*e)/16
    u=t+r-e/16
    assert 0 < 2*r < t < b < a < F(1,8)
    assert b < u < t+r and 2*r+u < 3*t and (1+2*e)*t < b
    assert (F(5,12)-e)*(u-b) > F(5,192)-2*e
    t,r,z=F(14,100),F(3,100),F(34,1000)
    a=F(1,6)-e/10
    u=a-e/10
    assert r < F(32,1000) < z and 2*z < t < u < a < F(1,6)
    assert u < t+r and 2*z+u < 2*t and 2*t+3*u < 1
print("PC-MPRS-01-042/PC-MPRS-01-030/PC-MPRS-01-027 exact margins:", 16, "examples")

# For each q, normalization lets us take d=1 and d'=v.
local = 0
for q in range(5,240):
    if not prime(q):
        continue
    sq={x*x%q for x in range(1,q)}
    passing=[x for x in range(1,q) if (1+x)%q in sq]
    assert len(passing)*2 == q-3
    for v in range(1,q):
        c=sum((1+v*x)%q in sq for x in passing)
        if v==1:
            assert c*2==q-3
        else:
            assert 4*c <= q-4-(1 if v in sq else -1) <= q-3
        local+=1
print("PC-MPRS-01-021 local quadratic pairs:",local)
R=[sum(1 for q in Q if x%q==y%q!=0) for x,y in product(D,repeat=2)]
assert sum(2**v for v in R)==sum(comb(v,t) for v in R for t in range(h+1))
for t in range(1,h+1):
    pairs=0
    for T in combinations(Q,t):
        P=prod(T)
        counts=Counter(a%P for a in D if gcd(a,P)==1)
        pairs+=sum(c*c for c in counts.values())
    assert pairs==sum(comb(v,t) for v in R)
    assert pairs*comb(s,t) <= len(D)**2 * 2**t * comb(h,t)
print("PC-MPRS-01-021 collision expansion:",len(R),"ordered pairs, diagonal included")

# Small OEIS values from A006931 and A394179, plus the mixed-class witness.
cases = [(3,561,False),(4,41041,False),(5,825265,False),(6,321197185,False),
         (3,8911,True),(4,1773289,True),(5,1419339691,True),(6,4077957961,True),
         (4,9585541,True)]
for n,N,qr in cases:
    P=list(factors(N))
    assert prod(P)==N and len(P)==len(set(P))==n
    assert all(prime(p) and (N-1)%(p-1)==0 for p in P)
    if qr:
        assert all(p%4==3 for p in P)
        u=N-1
        while not u%2:
            u//=2
        for b in range(-20,21):
            if gcd(b,N)==1:
                for sign in (1,-1):
                    assert (pow(b,u,N)==sign%N)==all(pow(b,(p-1)//2,p)==sign%p for p in P)
assert N%8==5 and all(pow(a,4,8)==1 for a in (1,3,5,7))
print("PC-MPRS-01-027/PC-MPRS-01-040 Korselt witnesses:",len(cases),"(membership only)")

def admitted(B):
    result=set()
    for eps in product((1,-1),repeat=len(B)):
        for mask in product((0,1),repeat=len(B)+1):
            b=prod(v for v,f in zip((-1,)+B,mask) if f)
            z=prod(v for v,f in zip((-1,)+eps,mask) if f)
            if b>0 and isqrt(b)**2==b and z!=1:
                break
        else:
            result.add(eps)
    return result

def symbols(B):
    S=sorted({q for b in B for q in factors(abs(b)) if q!=2})
    M=8*prod(S)
    def jac(b,a):
        ans=-1 if b<0 else 1
        for q in factors(abs(b)):
            if q==2:
                ans*= -1 if a%8==3 else 1
            else:
                ans*= (-1)**((q-1)//2)*(1 if pow(a,(q-1)//2,q)==1 else -1)
        return ans
    return {tuple(jac(b,a) for b in B) for a in range(3,M,4) if gcd(a,M)==1}
samples=[(2,3,6,-2),(-1,1,-9,9),(2,2,3,-5,15),(-3,5,7,-105),(-1,),()]
for B in samples:
    assert admitted(B)==symbols(B)
print("PC-MPRS-01-040 sign sets:",[len(admitted(B)) for B in samples])
print("Finite combinatorial identities verified.")
