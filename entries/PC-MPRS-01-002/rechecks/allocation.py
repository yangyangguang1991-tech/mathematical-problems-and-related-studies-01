"""Find a small CRT representative with two abundant divisors of A358414(2).

This optional construction searches a subset of the allocations. Final witnesses
are certified independently using exact integer operations.
"""
from bisect import bisect_left, bisect_right
from collections import defaultdict
from fractions import Fraction
from math import floor, isqrt, log, prod
from pathlib import Path
import json
import sys

def search(bits):
    ps=[p for p in range(5,854,2) if all(p%d for d in range(3,isqrt(p)+1,2))]
    powers=[p**sum(p<=e for e in (853,37,13,7,5)) for p in ps]
    divs=[(p*q-1)//(p-1) for p,q in zip(ps,powers)]
    total=Fraction(prod(divs),prod(powers))
    m=12*prod(powers)
    weights=[(-2*(m//q)*pow(m//q,-1,q))%m for q in powers]
    logs=[log(s/q) for s,q in zip(divs,powers)]
    fixed=len(ps)-8*bits
    assert fixed>=0
    fixedmask=0
    sums=[0.0,0.0]
    for i in range(fixed):
        j=int(sums[1]<sums[0])
        sums[j]+=logs[i]
        fixedmask|=j<<i
    fixedcrt=11*(m//12)*pow(m//12,-1,12)+sum(w for i,w in enumerate(weights) if fixedmask>>i&1)

    def initial(group):
        rows=[(fixedcrt if group==0 else 0,fixedmask if group==0 else 0,sums[1] if group==0 else 0)]
        # Interleave consecutive primes so that the eight abundance distributions overlap.
        for i in range(fixed+group,len(ps),8):
            rows.extend([(v+weights[i],mask|1<<i,h+logs[i]) for v,mask,h in rows])
        return [((v+m//2)%m-m//2,mask,h) for v,mask,h in rows]

    def merge(left,right,width):
        right.sort()
        vs=[v for v,_,_ in right]
        out=[]
        for x,mask,h in left:
            for j in range(bisect_left(vs,-x-width),bisect_right(vs,-x+width)):
                y,t,k=right[j]
                out.append((x+y,mask|t,h+k))
        return out

    def root(g):
        return merge(merge(initial(g),initial(g+1),m//(2<<bits)),
                     merge(initial(g+2),initial(g+3),m//(2<<bits)),m//(2<<(2*bits)))
    left=root(0)
    right=root(4)
    lo=log(2)
    width=log(float(total/4))
    hi=lo+width
    groups=defaultdict(list)
    for row in right:groups[floor(row[2]/width)].append(row)
    for rows in groups.values():rows.sort()
    best=m
    bestmask=None
    for x,mask,h in left:
        for k in range(floor((lo-h)/width)-1,floor((hi-h)/width)+2):
            rows=groups.get(k,[])
            j=bisect_left(rows,(-x,))
            while j<len(rows) and x+rows[j][0]<best:
                y,t,f=rows[j]
                if lo<h+f<hi:
                    combined=mask|t
                    group1=[i for i in range(len(ps)) if combined>>i&1]
                    frac=Fraction(prod(divs[i] for i in group1),prod(powers[i] for i in group1))
                    if 2<frac<total/2:
                        best,bestmask=x+y,combined
                        break
                j+=1
    assert bestmask is not None and best>12
    groups=[[p for i,p in enumerate(ps) if ((bestmask>>i)&1)==j] for j in (0,1)]
    for j,group in enumerate(groups):
        inds=[ps.index(p) for p in group]
        d=prod(powers[i] for i in inds)
        assert (best+2*j)%d==0 and prod(divs[i] for i in inds)>2*d
    assert best%12==11
    for z in (best-1,best+3):
        assert z%4==2 and z%3 and all(z%p for p in ps)
        cap=0
        while 854**(cap+1)<=z//2:cap+=1
        assert 3*854**cap<4*853**cap
    return dict(n=str(best),digits=len(str(best)),offset_two_primes=groups[1],levels=[853,37,13,7,5],
                largest_prime=853,odd_part_factor_cap=cap)

if __name__=="__main__":
    result=search(int(sys.argv[1]) if len(sys.argv)>1 else 16)
    print(json.dumps(result))
    if len(sys.argv)>2:
        Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
