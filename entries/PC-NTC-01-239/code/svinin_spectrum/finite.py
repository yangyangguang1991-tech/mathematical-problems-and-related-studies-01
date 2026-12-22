"""Exact small spectra, direct verification, and finite local optimizers. Standard library only."""
from array import array
from fractions import Fraction as Fr
from hashlib import sha256
from math import isqrt, prod, lcm, factorial
from collections import Counter
import json

def factor(n):
    r=2
    while r*r<=n:
        if n%r==0:
            v=0
            while n%r==0:n//=r;v+=1
            yield r,v
        r+=1 if r==2 else 2
    if n>1:yield n,1

def f(n):
    return prod(p**e for p,e in factor(n) if n%(p-1)==0)

def direct(m):
    return f(lcm(m,*(p-1 for p,e in factor(m))))==m

def hist(n=10**6):
    # M from all p-1, then detect excess valuations of F(M) over m.
    omega=bytearray(n+1)
    a=array('Q',range(n+1))
    # For the even m used here M(m) <= m * product(p-1) <= m^2.
    assert n*n<2**64
    need=[]
    for p in range(2,n+1):
        if omega[p]:continue
        for t in range(p,n+1,p):omega[t]+=1
        if 3<=p<=n//2:
            for t in range(2*p,n+1,2*p):a[t]=lcm(a[t],p-1)
            need.append((p,[(q,q**e) for q,e in factor(p-1)]))
    ok=bytearray([1])*(n+1)
    for p,checks in need:
        for t in range(2*p,n+1,2*p):
            if any(t%v and a[t]%(q-1)==0 for q,v in checks):ok[t]=0
    counts=Counter()
    h=sha256()
    out=[]
    seq=[]
    for t in range(2,n+1,2):
        if t<=30000 or t%1000==0:assert direct(t)==ok[t],t
        if ok[t]:
            counts[omega[t]]+=1
            if len(seq)<32:seq.append(t)
            h.update(f'{t}\n'.encode('ascii'))
        if t in (10,50,100,1000,10000,100000,10**6,n):
            assert counts[1]==t.bit_length()-1
            out.append(dict(x=t,number=sum(counts.values()),omega={str(i):counts[i] for i in sorted(counts)}))
    assert not direct(1034) and direct(42) and direct(22) and not direct(10)
    if n==10**6:assert sum(counts.values())==80964
    return dict(rows=out,first=seq,indices_sha256=h.hexdigest())

def prime(n):
    if n<2:return False
    if n%2==0:return n==2
    return all(n%t for t in range(3,isqrt(n)+1,2))

def local(y):
    L=lcm(*range(1,y+1))
    assert L<2**33
    pr=list(factor(L))
    ds=[1]
    for p,a in pr:ds=[m*p**j for m in ds for j in range(a+1)]
    G=[n+1 for n in ds if n+1>y and prime(n+1)]
    def value(d):
        e=dict(factor(d))
        v=[p**e.get(p,0)*(p-1) for p,a in pr]+[q-1 for q in G if d%(q-1)==0]
        return Fr(prod(t-1 for t in v),prod(v))
    vals={d:value(d) for d in ds if d%2==0}
    b=max(vals.values())
    return dict(y=y,L=L,choices=len(vals),G_L=len(G),b_L=str(vals[L]),beta=str(b),
                maximizers=sorted(d for d,v in vals.items() if v==b))

def moments():
    a,b,v=Fr(201,100),Fr(401,100),Fr(2,1000)
    r=Fr(699,1000)
    assert sum(r**j/factorial(j) for j in range(5))>a
    upper=r+(1/a-1/b)/(1-v/a)+3/(4*(b-v)**2)
    assert upper<Fr(995,1000)
    return str(upper)

def run():
    return dict(spectrum=hist(),finite_products=[local(y) for y in range(2,25)],moment_bound=moments())

if __name__=='__main__':print(json.dumps(run(),indent=2))
