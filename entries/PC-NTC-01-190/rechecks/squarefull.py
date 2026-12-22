"""Classify every squarefull modulus for the doubled inverse-coordinate-sum bound.
No third-party packages. Use python squarefull.py --write to generate the certificate.
"""
from argparse import ArgumentParser
from functools import lru_cache
from hashlib import sha256
import json
from math import gcd, isqrt, prod
from pathlib import Path

OUT = Path(__file__).resolve().parent
DEN = 65536
SCALE = 1000
PRIME_LIMIT = 65536
TRACE_LIMIT = 140000

def require(condition, message):
    if not condition:
        raise ArithmeticError(message)

def primes(limit):
    sieve = bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit-p*p)//p+1)
    return [p for p in range(5,limit+1) if sieve[p]]

def upper_weight(p):
    # g(x)=(2x+2)/(x*x-3)+1/(x*x) decreases for x>sqrt(3).
    t = isqrt(SCALE*SCALE*p)
    v = t*t
    diff = v-3*SCALE*SCALE
    num = (2*t+2*SCALE)*SCALE*v + SCALE*SCALE*diff
    denom = diff*v
    if (p+1)*denom < p*num:
        num,denom = p+1,p
    return (DEN*num + denom-1)//denom

def local_trace(s,p):
    if p==2 and s%2:
        return False
    d = (s//2)**2-1 if p==2 else s*s-4
    odd_val = False
    while d%p==0:
        d//=p
        odd_val=not odd_val
    if odd_val:
        return False
    return d%8==1 if p==2 else pow(d%p,(p-1)//2,p)==1

def counts(c):
    sums={x+pow(x,-1,c) for x in range(1,c) if gcd(x,c)==1}
    return len(sums),len({s%c for s in sums})

def permitted_numbers(support,limit):
    values=[1]
    for p in support:
        expanded=[]
        for n in values:
            q=n*(p if p in (2,3) else p*p)
            while q<=limit:
                expanded.append(q)
                q*=p
        values=expanded
    return sorted(c for c in values if c>=2)

def solve():
    plist=primes(PRIME_LIMIT)
    weights=[upper_weight(p) for p in plist]
    require(all(x>=y for x,y in zip(weights,weights[1:])),"monotonic rational envelope")
    boosted=[p for p,w in zip(plist,weights) if w>DEN]
    require(boosted==[5,7,11],"unexpected initial weights")
    boost=prod(weights[:len(boosted)])
    require(2*boost < 3*DEN**len(boosted),"large prime cutoff")
    usable=sum(64*boost*w >= DEN**(len(boosted)+1) for w in weights)
    plist=plist[:usable]
    weights=weights[:usable]
    # A positive local result at every exponent follows as soon as one trace fits.
    # The cutoff is only an accelerator. The second stage handles all omissions.
    traces=[s for s in range(3,TRACE_LIMIT+1) if local_trace(s,2) and local_trace(s,3)]
    all_mask=(1<<len(traces))-1
    @lru_cache(None)
    def mask_at(p):
        skip=bytearray((len(traces)+7)//8)
        for i,s in enumerate(traces):
            if local_trace(s,p):
                skip[i//8] |= 1<<(i%8)
        return int.from_bytes(skip,"little")

    @lru_cache(None)
    def extra_mask(p,block):
        length=256<<block
        start=length-256
        bits=bytearray((length+7)//8)
        for i in range(length):
            s=686+3456*(start+i)
            if local_trace(s,p):
                bits[i//8] |= 1<<(i%8)
        return int.from_bytes(bits,"little")

    def extra_witness(support,rad):
        block=0
        while 686+3456*((256<<block)-256)<=2*rad:
            length=256<<block
            mask=(1<<length)-1
            for p in support:
                mask &= extra_mask(p,block)
                if not mask:
                    break
            if mask:
                s=686+3456*(length-256+(mask&-mask).bit_length()-1)
                return s if s<=2*rad else None
            block+=1
        return None

    total=0
    by_length={}
    stage2=[]
    accepted=[]
    final_candidates=[]
    support_hash=sha256()
    trace_hash=sha256()
    def register(support,rad,mask):
        nonlocal total
        total+=1
        k=len(support)
        by_length[k]=by_length.get(k,0)+1
        support_hash.update((str(rad)+"\n").encode())
        s=traces[(mask&-mask).bit_length()-1] if mask else extra_witness(support,rad)
        if s is not None and s<=2*rad:
            trace_hash.update((str(rad)+","+str(s)+"\n").encode())
            return
        stage2.append(support)
    def extend(i,support,rad,mask,numerator,denominator):
        register(support,rad,mask)
        for j in range(i,len(plist)):
            w=weights[j]
            if 64*numerator*w < denominator*DEN:
                break
            p=plist[j]
            extend(j+1,support+(p,),rad*p,mask&mask_at(p),numerator*w,denominator*DEN)

    for subset in range(1<<len(boosted)):
        chosen=tuple(p for j,p in enumerate(boosted) if subset>>j&1)
        mask=all_mask
        for p in chosen:
            mask &= mask_at(p)
        num=prod(w for j,w in enumerate(weights[:len(boosted)]) if subset>>j&1)
        extend(len(boosted),chosen,prod(chosen),mask,num,DEN**len(chosen))

    @lru_cache(None)
    def small_trace_block(small,block):
        start=3+8192*block
        interval=range(start,start+8192)
        if not small:
            return interval
        return tuple(s for s in interval if all(local_trace(s,p) for p in small))

    def first_trace(large,small):
        block=0
        while True:
            for s in small_trace_block(small,block):
                if all(local_trace(s,p) for p in large):
                    return s
            block+=1

    print("support sieve",total,"second stage",len(stage2),flush=True)
    relaxed=[]
    for large in stage2:
        for small in ((),(2,),(3,),(2,3)):
            support=small+large
            if not support: continue
            s=first_trace(large,small)
            bound=s*s//4-1
            if bound<prod(small)*prod(large)**2:continue
            for c in permitted_numbers(support,bound):
                if not any((x*(s-x)-1)%c==0 for x in range(1,s//2+1)):
                    continue
                # Further universal local traces can disprove equality cheaply.
                if any(all(local_trace(t,p) for p in support) and
                       all((x*(t-x)-1)%c for x in range(1,t//2+1))
                       for t in range(s+1,min(2000,c-1)+1)):
                    continue
                a,b=counts(c)
                final_candidates.append([c,s,a,b])
                if a==2*b:
                    relaxed.append(c)
                    if all(c%(p*p)==0 for p in small):
                        accepted.append(c)
    final_candidates.sort()
    accepted.sort()
    require(len(accepted)==len(set(accepted)),"repeated modulus")
    return dict(prime_cutoff=PRIME_LIMIT,largest_in_envelope=plist[-1],
        universal_trace_ceiling=TRACE_LIMIT,universal_traces=len(traces),support_candidates=total,
        supports_per_size={str(k):n for k,n in sorted(by_length.items())},
        support_stream_sha256=support_hash.hexdigest(),removed_by_uniform_small_trace=total-len(stage2),
        trace_stream_sha256=trace_hash.hexdigest(),remaining_supports=[list(s) for s in stage2],
        fully_enumerated=final_candidates,equality=accepted,
        equality_relaxed=sorted(relaxed))

if __name__=="__main__":
    result=solve()
    require(json.loads((OUT/"squarefull.json").read_bytes())==result,"saved squarefull certificate differs")
    print(json.dumps({k:v for k,v in result.items() if k not in ("remaining_supports","fully_enumerated")},indent=2))
    print("Stage two supports",len(result["remaining_supports"]),"enumerated moduli",len(result["fully_enumerated"]))
