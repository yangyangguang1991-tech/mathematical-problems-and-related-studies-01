"""Certify the distinct-monomial locus by factoring pairwise resultants over Z.

Python 3.10+ and python-flint 0.8.0. Each optional slice treats a consecutive
part of the ordered list of possible first vanishing nonvertical components.
"""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from time import monotonic
import argparse
import json

from flint import fmpz_poly
from rational_models import components, counts_with_relations

HERE=Path(__file__).resolve().parent
BOUND=-3


def family(group):
    source=HERE/('model216.json' if group==1 else f'model_group_{group}.json')
    row=json.loads(source.read_bytes())
    exponents=list(map(tuple,row['exponents']))
    polynomials, incidences, _, _=components(exponents)
    nonvertical=[]
    vertical={}
    for key,polynomial in polynomials.items():
        if any(j>0 for (i,j),coefficient in key):
            nonvertical.append((key,polynomial,incidences[key]))
        else:
            coeff=dense_x(polynomial)
            assert coeff not in vertical
            vertical[coeff]=incidences[key]
    nonvertical.sort(key=lambda item:(-len(item[2]),item[0]))
    # On x=1 or y=1 at least two monomials coincide in each of the five inputs.
    assert len({a for a,b in exponents})<len(exponents)
    assert len({b for a,b in exponents})<len(exponents)
    return exponents,nonvertical,vertical


def dense_x(polynomial):
    coeff=[0]*(int(polynomial.degrees()[0])+1)
    for (i,j),value in polynomial.terms():
        assert j==0
        coeff[i]=int(value)
    first=next(i for i,value in enumerate(coeff) if value)
    if coeff[-1]<0:
        return tuple(-v for v in coeff[first:])
    return tuple(coeff[first:])


@lru_cache(maxsize=65536)
def positive_factors(coeff):
    if len(coeff)==1:
        return ()
    factors=[]
    for polynomial,_ in fmpz_poly(list(coeff)).factor()[1]:
        h=tuple(map(int,polynomial.coeffs()))
        # x=0 has already been removed; x=1 is in the coincident branch.
        if min(h)<0<max(h) and h!=(-1,1):
            factors.append(h)
    return tuple(factors)


def factor_signature(nonvertical):
    data=[(key,relations) for key,f,relations in nonvertical]
    return sha256(json.dumps(data,separators=(',',':')).encode()).hexdigest()


def project(group,start=0,stop=None,bound=BOUND):
    E,F,V=family(group)
    n=len(E)
    stop=len(F) if stop is None else min(stop,len(F))
    assert 0<=start<=stop
    single=[counts_with_relations(n,eqs) for key,f,eqs in F]
    single += [counts_with_relations(n,eqs) for eqs in V.values()]
    generic=counts_with_relations(n,[])
    largest_single=max(s-d for s,d in [generic]+single)
    assert largest_single<=bound
    weights=[len(eqs) for key,f,eqs in F]
    stats=Counter()
    survivors=[]
    clock=monotonic()
    for i in range(start,stop):
        key,f,forced=F[i]
        fs,fd=single[i]
        buckets=defaultdict(list)
        for j in range(i+1,len(F)):
            resultant=f.resultant(F[j][1],1)
            if not resultant:
                raise ArithmeticError(f'Noncoprime components {i}, {j}')
            for h in positive_factors(dense_x(resultant)):
                buckets[h].append(j)
        stats['resultants']+=len(F)-i-1
        for h in V:
            buckets.setdefault(h,[])
        stats['projection_buckets']+=len(buckets)
        for h,js in buckets.items():
            ve=V.get(h,())
            # Each extra relation can merge at most four directed differences.
            if fs-fd+4*(len(js)*weights[i]+len(ve))<=bound:
                continue
            if fs-fd+4*(sum(weights[j] for j in js)+len(ve))<=bound:
                continue
            stats['weighted_survivors']+=1
            required=list(forced)+list(ve)
            smax=counts_with_relations(n,required)[0] if ve else fs
            possible=set(required)
            for j in js:
                possible.update(F[j][2])
            dmin=counts_with_relations(n,possible)[1]
            if smax-dmin>bound:
                survivors.append([i,list(h),js,smax,dmin])
        if (i-start+1)%200==0:
            print('group',group,'through',i+1,'of',stop,'raw survivors',len(survivors),
                  'seconds',round(monotonic()-clock,1),flush=True)
    return dict(group=group,distinct_elements=n,bound=bound,start=start,stop=stop,
                nonvertical=len(F),vertical=len(V),component_signature=factor_signature(F),
                max_zero_or_single=largest_single,stats=dict(stats),survivors=survivors)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('group',type=int,choices=range(1,6))
    parser.add_argument('--start',type=int,default=0)
    parser.add_argument('--stop',type=int)
    parser.add_argument('--bound',type=int,default=BOUND)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=project(args.group,args.start,args.stop,args.bound)
    dest=args.output or HERE/f'projection_{args.group}.json'
    dest.write_text(json.dumps(result,separators=(',',':'))+'\n',encoding='utf8')
    print('written',dest,'surviving fibers',len(result['survivors']),'stats',result['stats'])
