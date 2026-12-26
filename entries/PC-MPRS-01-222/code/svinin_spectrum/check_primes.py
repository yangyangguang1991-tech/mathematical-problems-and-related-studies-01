"""Exact checks for the examples. The asymptotic theorems do not use these values."""
from math import isqrt
from hashlib import sha256
import json

def primes(N):
    a=bytearray([1])*(N+1)
    a[:2]=bytes(2)
    for p in range(2,isqrt(N)+1):
        if a[p]:a[p*p::p]=bytes((N-p*p)//p+1)
    return a

def greedy(a,r,Q,stop):
    forbidden=bytearray(stop+1)
    recent=[]
    first={}
    counts={}
    acc=[]
    totals={}
    for p in range(Q,stop+1):
        if not a[p]:continue
        if forbidden[p]:
            recent.clear()
            continue
        acc.append(p)
        recent.append(p)
        for length in range(2,len(recent)+1):
            first.setdefault(str(length),recent[-length:])
            counts[str(length)]=counts.get(str(length),0)+1
        for t in range(1,r+1):
            if p+t<=stop:forbidden[p+t::p]=b'\1'*((stop-t)//p)
    for n in sorted({10**i for i in range(1,9) if 10**i<=stop}|{stop}):
        totals[str(n)]=sum(q<=n for q in acc)
    # A separate test by trial division, using no arithmetic-progression marking.
    trial=[]
    for p in range(Q,min(stop,50000)+1):
        if not a[p]:continue
        if all(p%g not in range(1,r+1) for g in trial):trial.append(p)
    assert [p for p in acc if p<=min(stop,50000)]==trial
    for v in first.values():
        assert v==[n for n in range(v[0],v[-1]+1) if a[n]]
        assert all(p in acc for p in v)
    row=dict(r=r,start=Q,first=acc[:30],cardinality=totals,first_runs=first,runs=counts)
    if r==1 and Q==3:
        assert len(acc)==159989 and acc[-1]==11321273
        D=10**28
        floor0=sum(D//p for p in acc[:-1])
        floor1=floor0+D//acc[-1]
        assert floor0+len(acc)-1<D<floor1
        row['reciprocal_crossing']=dict(index=len(acc),last=acc[-1],denominator=str(D),
           before_upper=str(floor0+len(acc)-1),after_lower=str(floor1),after_upper=str(floor1+len(acc)))
        row['normalized_10000_sha256']=sha256(''.join(f'{i} {p}\n' for i,p in enumerate(acc[:10000],1)).encode('ascii')).hexdigest()
    return row

def run():
    a=primes(11321273)
    return [greedy(a,*args) for args in ((1,3,11321273),(1,5,10**6),(2,5,10**6),(3,7,10**6),(4,7,10**6))]

if __name__=='__main__':print(json.dumps(run(),indent=2))
