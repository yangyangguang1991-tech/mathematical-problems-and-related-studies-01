"""Decide additive dominance for every positive rational realization of a fixed exponent set.

Requires python-flint 0.8.0. Usage: python rational_models.py [comma-separated 3-smooth integers]
The full-rank branch treats rational points of a union of plane curves. Distinct
 irreducible components give a nonzero resultant. Rank one is covered by the
 rational geometric-progression Sidon theorem, independently of the code.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import gcd, isqrt
import json
from pathlib import Path
from time import monotonic

from flint import fmpz, fmpz_mpoly_ctx, fmpz_poly

DEFAULT = (2,3,4,6,8,9,27,32,72,96,108,144,216)

def exponents(n):
    row=[]
    for p in (2,3):
        a=0
        while n%p==0:
            n//=p
            a+=1
        row.append(a)
    if n!=1:raise ValueError('Input must consist of positive 3-smooth integers')
    return tuple(row)

def components(E):
    n=len(E)
    ctx=fmpz_mpoly_ctx.get(('x','y'))
    seen={}
    polys={}
    support=defaultdict(list)
    eq=[]
    for (a,b),(c,d) in combinations(combinations_with_replacement(range(n),2),2):
        if {a,b}&{c,d} or (a==b and c==d):
            continue
        coeff=defaultdict(int)
        for i,s in ((a,1),(b,1),(c,-1),(d,-1)):
            coeff[E[i]]+=s
        mi=min(i for i,j in coeff); mj=min(j for i,j in coeff)
        norm=sorted(((i-mi,j-mj),z) for (i,j),z in coeff.items())
        sig=1 if norm[0][1]>0 else -1
        norm=tuple((ij,z*sig) for ij,z in norm)
        if norm not in seen:
            _, factors=ctx.from_dict(dict(norm)).factor()
            names=[]
            for f,_ in factors:
                if f.leading_coefficient()<0:f=-f
                terms=tuple((tuple(int(t) for t in ij),int(z)) for ij,z in f.terms())
                cs=[v for _,v in terms]
                if min(cs)>0 or max(cs)<0 or (len(cs)==2 and cs[0]==-cs[1]):
                    continue
                # Uniformly signed factors cannot vanish in the positive
                # quadrant. A signed unit binomial would force rank one.
                polys[terms]=f
                names.append(terms)
            seen[norm]=names
        for h in seen[norm]:
            support[h].append((a,b,c,d))
        eq.append((a,b,c,d))
    return polys,support,len(eq),len(seen)

def counts_with_relations(n,relations):
    # Start with algebraically distinct unordered sums and ordered differences;
    # join exactly the labels identified by the specified additive equations.
    pairs=list(combinations_with_replacement(range(n),2))
    sid={p:i for i,p in enumerate(pairs)}
    diffs=[(a,b) for a in range(n) for b in range(n) if a!=b]
    did={p:i for i,p in enumerate(diffs)}
    s=list(range(len(sid))); d=list(range(len(did)))
    def merge(par,u,v):
        while u!=par[u]:u=par[u]
        while v!=par[v]:v=par[v]
        par[u]=v
    for a,b,c,e in relations:
        merge(s,sid[(a,b)],sid[(c,e)])
        for i,j,k,l in ((a,c,e,b),(a,e,c,b),(c,a,b,e),(e,a,b,c)):
            merge(d,did[(i,j)],did[(k,l)])
    S=sum(i==v for i,v in enumerate(s))
    D=1+sum(i==v for i,v in enumerate(d))
    return S,D

@lru_cache(None)
def divisors(z):
    values=[1]
    for p,e in fmpz(z).factor():
        old=values[:]; q=1
        for _ in range(e):
            q*=int(p)
            values.extend(v*q for v in old)
    return values

def possible_ratios(a,b):
    return ((p,q) for p in divisors(abs(a)) for q in divisors(abs(b)) if gcd(p,q)==1)

def rational_roots(coeff):
    # coeff[i] is the coefficient of degree i. Zero roots are irrelevant.
    nz=[i for i,a in enumerate(coeff) if a]
    if len(nz)<2:return set()
    coeff=coeff[nz[0]:nz[-1]+1]
    if len(coeff)==2:
        roots=[Fraction(-coeff[0],coeff[1])]
    elif len(coeff)==3:
        a,b,c=coeff[2],coeff[1],coeff[0]
        delta=b*b-4*a*c
        if delta<0 or isqrt(delta)**2!=delta:return set()
        roots=[Fraction(-b+v,2*a) for v in (-isqrt(delta),isqrt(delta))]
    else:
        _,factors=fmpz_poly(coeff).factor()
        roots=[Fraction(-int(f[0]),int(f[1])) for f,e in factors if f.degree()==1]
    return {(r.numerator,r.denominator) for r in roots if r>0}

def candidates_xy(polys):
    yforms=[(h,f) for h,f in polys.items() if any(j>0 for (i,j),_ in h)]
    xset=set()
    for h in polys:
        if all(j==0 for (i,j),_ in h):
            coeff=[0]*(max(i for (i,j),_ in h)+1)
            for (i,j),c in h:coeff[i]=c
            xset.update(rational_roots(coeff))
    # Coefficient bounds from all resultants can be combined into a modest
    # superset of rational x-coordinates. No numeric root finding is used.
    ends=set(); tests=0
    for (_,f),(_,g) in combinations(yforms,2):
        r=f.resultant(g,1)
        if not r:raise ArithmeticError('Distinct nonvertical irreducibles have zero resultant')
        if len(r)>1:
            coeff=r.coeffs()
            ends.add((abs(int(coeff[-1])),abs(int(coeff[0]))))
        tests+=1
    for a,b in ends:xset.update(possible_ratios(a,b))
    return xset,tests,len(ends)

def verify_shape(A,stage=False):
    E=list(map(exponents,A)); n=len(E)
    polys,support,ne,nuniq=components(E)
    generic=counts_with_relations(n,[])
    singles=[counts_with_relations(n,support[h]) for h in polys]
    maxcurve=max((s-d for s,d in [generic]+singles))
    print('n',n,'equations',ne,'factors',len(polys),'max one-component gap',maxcurve,flush=True)
    if maxcurve>0:raise ValueError('Positive generic curve found; inspect its rational points')
    if stage:return
    xset,nres,nends=candidates_xy(polys)
    print('resultants',nres,'endpoint coefficient pairs',nends,'possible x',len(xset),flush=True)
    max_i=max(i for i,j in E)
    max_j=max(j for i,j in E)
    special=0; best=None; best_pair=None; positive=[]
    for p,q in sorted(xset):
        if p==q:continue
        roots=set()
        for h in polys:
            c=[0]*(max_j+1)
            for (i,j),s in h:c[j]+=s*p**i*q**(max_i-i)
            # Vertical curves specialize to the zero polynomial. Their generic
            # behavior was counted above; a second, distinct factor is needed.
            if any(c):roots.update(rational_roots(c))
        for u,v in roots:
            if u==v:continue
            vals={p**i*q**(max_i-i)*u**j*v**(max_j-j) for i,j in E}
            if len(vals)!=n:continue   # a collision forces multiplicative rank one
            s=len({a+b for a in vals for b in vals})
            d=len({a-b for a in vals for b in vals})
            special+=1
            if best is None or s-d>best:
                best=s-d; best_pair=(p,q,u,v,s,d)
            if s>d:positive.append((p,q,u,v,s,d))
    return {'input':A,'exponents':E,'raw_equations':ne,'normalized_equations':nuniq,
            'retained_irreducibles':len(polys),'max_generic_or_single_factor_gap':maxcurve,
            'resultants':nres,'distinct_endpoint_pairs':nends,'candidate_x_count':len(xset),
            'specializations_checked':special,'max_checked_gap':best,'max_example':best_pair,
            'additively_dominant':positive}

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('set',nargs='?',default=','.join(map(str,DEFAULT)))
    ap.add_argument('--factors-only',action='store_true')
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    start=monotonic()
    A=tuple(map(int,args.set.split(',')))
    if min(A)<=0 or len(set(A))!=len(A):raise ValueError('Require distinct positives')
    result=verify_shape(A,args.factors_only)
    if result:
        txt=json.dumps(result,indent=2)+'\n'
        if args.output:args.output.write_text(txt,encoding='utf8')
        print(txt)
    print('elapsed',round(monotonic()-start,2),flush=True)
