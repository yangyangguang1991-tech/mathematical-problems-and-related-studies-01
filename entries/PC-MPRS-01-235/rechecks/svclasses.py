"""Proof certificates for Svinin's prime classes and OEIS A193267. Python 3.9+ standard library."""
from math import prod,lcm,gcd,isqrt,comb
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
import json,hashlib
if not __debug__:
    raise SystemExit('Do not optimize away the assertions.')
import sys
base=Path(sys.argv[1]) if len(sys.argv)>1 else None

@lru_cache(maxsize=None)
def factors(n):
    assert n>0
    a=2
    out={}
    while a*a<=n:
        while n%a==0:
            n//=a
            out[a]=out.get(a,0)+1
        a+=1
    if n>1:out[n]=1
    return out

def prime(n):
    return n>1 and n in factors(n)

def F(n):
    return prod(r**e for r,e in factors(n).items() if n%(r-1)==0)

def M(m):
    return lcm(m,*(r-1 for r in factors(m)))

def profile(m,a,h):
    assert h>=1 and gcd(a,h)==1
    g=gcd(a-1,h); n=lcm(M(m),g)
    return (m%2==0 and gcd(n,h)==g and F(n)==m)

def check_file(aid,seq):
    raw=(base/(aid+'_b.txt')).read_bytes()
    data=[tuple(map(int,t.split())) for t in raw.decode('utf8').splitlines() if t.strip() and not t.startswith('#')]
    assert list(enumerate(seq,1))==data
    return dict(aid=aid,terms=len(data),sha256=hashlib.sha256(raw).hexdigest())

def bfiles():
    return [check_file('A193267',[F(n) for n in range(1,2001)]),
            check_file('A195989',[F(2*n)//2 for n in range(1,2001)]),
            check_file('A300330',[n//F(n) for n in range(1,2001)]),
            check_file('A300711',[2*n//F(2*n) for n in range(1,10001)]),
            check_file('A069040',[n for n in range(1,30740) if F(2*n)==2])]

def irregular():
    # B_0=1 and sum_{k=0}^j binom(j+1,k) B_k=0 for j>0.
    B=[Fraction(1)]
    for j in range(1,25):
        B.append(-sum(comb(j+1,k)*B[k] for k in range(j))/(j+1))
    assert B[24]==Fraction(-236364091,2730)
    assert 236364091 == 103*2294797
    p,q=2473,103
    assert prime(p) and prime(q) and F(p-1)==24 and (p-1)%(q-1)==24
    R=sum(pow(a,p-1,q**4) for a in range(1,q))%q**4
    assert R==84*q**3==91789068
    failures=[]
    nprimes=candidates=0
    for p in range(3,2474,2):
        if not prime(p):continue
        nprimes+=1
        for r in factors(p-1):
            j=(p-1)%(r-1)
            if not j:continue
            assert 2<=j<=r-3 and j%2==0
            candidates+=1
            # For 2<=j<=r-3 even, Faulhaber gives sum(a^j) == r*B_j mod r^2.
            if sum(pow(a,j,r*r) for a in range(1,r))%(r*r)==0:
                failures.append([p,r,j])
    assert failures==[[2473,103,24]]
    return dict(B24=str(B[24]),sum_a2472_mod_103pow4=R,normalized=R//103**3,
                primes_tested=nprimes,admissible_pairs=candidates,failures=failures)

def classify():
    P=[p for p in range(3,25000,2) if prime(p)]
    witnesses={}
    first_exception=None
    for p in P:
        m=F(p-1)
        assert F(M(m))==m and (p-1)%M(m)==0
        witnesses.setdefault(m,p)
        for h in range(1,101):
            if gcd(p,h)==1:assert profile(m,p%h,h)
        if p%12==11 and m!=2 and first_exception is None:
            first_exception=[p,m]
        assert F(M(2*p))==p*m
    assert first_exception==[1871,22]
    assert F(M(3742))==1871*22
    empty=[m for m in range(2,51,2) if F(M(m))!=m]
    assert empty==[10,14,26,28,30,34,38,44,50]
    assert all(m in witnesses for m in set(range(2,51,2))-set(empty))
    return dict(sampled_primes=len(P),witness_moduli='1..100 coprime to the prime',
                least_representatives_to_50={m:witnesses[m] for m in sorted(witnesses) if m<=50},
                empty_even_to_50=empty,first_exception_r_mod12=first_exception,
                example_3742=dict(M=M(3742),F_of_M=F(M(3742))),
                selected_counts={str(x):sum(F(M(m))==m for m in range(2,x+1,2)) for x in [100,1000,10000]})

def power():
    for k in range(1,301):
        N=2*k
        assert (sum(pow(i,N,N) for i in range(1,N+1))%N==k*k%N)==(F(N)==2)
    # Test compatibility against exact gcd residues modulo M, including 2.
    cases=0
    for h in range(1,21):
        for a in range(1,h+1):
            if gcd(a,h)>1:continue
            for mu in range(2,101,2):
                d=lcm(M(mu),gcd(a-1,h))
                if profile(mu,a,h):
                    # Construct a unit with the required exact valuations
                    # at all primes up to max(h,mu). All primes of d are here.
                    mm=h;z=a
                    for r in range(2,max(h,mu)+1):
                        if not prime(r):continue
                        e=factors(d).get(r,0)
                        H=lcm(mm,r**(e+1))
                        for b in range(z,H+1,mm):
                            if b%r and (b-1)%r**e==0 and (b-1)%r**(e+1):
                                z=b
                                break
                        else:raise AssertionError((h,a,mu,r))
                        mm=H
                    assert z%h==a%h and gcd(mm,z)==1
                    assert gcd(z-1,mm)==d and F(d)==mu
                    cases+=1
    return dict(power_sum_indices=300,compatible_classes=cases)

if __name__=='__main__':
    report=dict(irregular=irregular(), classes=classify(), finite=power())
    if base is not None:
        report['external']=bfiles()
    print(json.dumps(report,indent=2))
