"""Independent second projection and rational univariate representation over Q."""
import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement
import hashlib
import json
import os
from pathlib import Path
import sys
import time

HERE=Path(__file__).resolve().parent
MODELS=HERE.parent
sys.path.insert(0,str(HERE/'peer_flint'))
from flint import fmpq, fmpq_mat, fmpq_poly, fmpz_mpoly_ctx, fmpz_poly

CTX=fmpz_mpoly_ctx.get(('x','y'))
T=fmpq_poly([0,1])


def key(poly):
    if poly.leading_coefficient()<0:
        poly=-poly
    return tuple((tuple(map(int,ij)),int(c)) for ij,c in poly.terms())


def polys(E):
    incidence=defaultdict(list)
    splits={}
    pairs=list(combinations_with_replacement(range(len(E)),2))
    for (i,j),(k,l) in combinations(pairs,2):
        if {i,j}&{k,l} or (i==j and k==l):
            continue
        p=Counter((E[i],E[j])); p.subtract((E[k],E[l]))
        low=tuple(min(t[z] for t in p) for z in range(2))
        terms=sorted(((a-low[0],b-low[1]),c) for (a,b),c in p.items())
        if terms[0][1]<0:
            terms=[(t,-c) for t,c in terms]
        sig=tuple(terms)
        if sig not in splits:
            ids=[]
            for g,e in CTX.from_dict(dict(sig)).factor()[1]:
                f=key(g); co=[c for t,c in f]
                if min(co)>=0 or max(co)<=0 or (len(co)==2 and co[0]==-co[1]):
                    continue
                ids.append(f)
            splits[sig]=ids
        for f in splits[sig]:
            incidence[f].append((i,j,k,l))
    ids=sorted((f for f in incidence if any(v for (u,v),c in f)),key=lambda f:(-len(incidence[f]),f))
    vertical={}
    for f in incidence:
        if not any(v for (u,v),c in f):
            deg=max(u for (u,v),c in f); a=[0]*(deg+1)
            for (u,v),c in f:a[u]=c
            vertical[tuple(a)]=incidence[f]
    return ids,incidence,vertical


def counts(n,eqs):
    sums=list(combinations_with_replacement(range(n),2))
    diffs=[(i,j) for i in range(n) for j in range(n) if i!=j]
    def classes(items,edges):
        graph={p:[] for p in items}
        for a,b in edges:
            graph[a].append(b);graph[b].append(a)
        found=set();out=0
        for p in items:
            if p in found:continue
            out+=1;found.add(p);stack=[p]
            while stack:
                for q in graph[stack.pop()]:
                    if q not in found:found.add(q);stack.append(q)
        return out
    s=classes(sums,[((i,j),(k,l)) for i,j,k,l in eqs]); d=[]
    for i,j,k,l in eqs:
        for a,b,c,e in ((i,k,l,j),(i,l,k,j),(k,i,j,l),(l,i,j,k)):
            d.append(((a,b),(c,e)))
    return s,1+classes(diffs,d)


def factors(poly,axis):
    assert poly
    coeff=[0]*(poly.degrees()[axis]+1)
    for ij,c in poly.terms():
        assert ij[1-axis]==0
        coeff[ij[axis]]=int(c)
    result=[]
    for f,e in fmpz_poly(coeff).factor()[1]:
        row=tuple(map(int,f.coeffs()))
        if min(row)<0<max(row) and row!=(-1,1):result.append(row)
    return result


def projection_check(group,source,transpose=False):
    base=MODELS
    src=json.loads((base/('model216.json' if group==1 else f'model_group_{group}.json')).read_bytes())
    E=list(map(tuple,src['exponents'])); n=len(E)
    if transpose:E=[(b,a) for a,b in E]
    ids,inc,vertical=polys(E); F=[CTX.from_dict(dict(h)) for h in ids]
    sig=hashlib.sha256(json.dumps([(h,inc[h]) for h in ids],separators=(',',':')).encode()).hexdigest()
    assert sig==source['component_signature']
    @cache
    def ordinate(i,h):
        hx=CTX.from_dict({(j,0):v for j,v in enumerate(h) if v})
        return tuple(factors(F[i].resultant(hx,0),1))
    by_pair={};stats=Counter(); rawpairs=set()
    for i,h0,js,smax,dmin in source['survivors']:
        h=tuple(h0); forced=inc[ids[i]]+vertical.get(h,[])
        assert counts(n,forced)[0]==smax
        possible=set(forced)
        for j in js:possible.update(inc[ids[j]])
        assert counts(n,possible)[1]==dmin
        for k in ordinate(i,h):
            rawpairs.add((h,k));stats['candidate_ordinates']+=1
            possible=set(forced)
            for j in js:
                if k in ordinate(j,h):possible.update(inc[ids[j]])
            d=counts(n,possible)[1]
            if smax-d<=source['bound']:
                stats['closed_by_two_projections']+=1
            else:
                by_pair.setdefault((h,k),[]).append(i)
    stats['distinct_candidate_pairs_before_filter']=len(rawpairs)
    return E,by_pair,stats,sig


def trace_query(H,g):
    # Cauchy index of H' g / H; H is irreducible and squarefree.
    p=H; q=(H.derivative()*g)%H; chain=[p]
    while q:
        chain.append(q);p,q=q,-(p%q)
    def signs(negative):
        return [(1 if f.leading_coefficient()>0 else -1)*(-1 if negative and f.degree()%2 else 1) for f in chain]
    def variation(ss):return sum(u!=v for u,v in zip(ss,ss[1:]))
    return variation(signs(True))-variation(signs(False))


def orbit_fields(h,k):
    a=len(h)-1;b=len(k)-1;N=a*b
    def pos(i,j):return i*b+j
    X=fmpq_mat(N,N);Y=fmpq_mat(N,N)
    for i in range(a):
        for j in range(b):
            col=pos(i,j)
            if i+1<a:X[pos(i+1,j),col]=1
            else:
                for t in range(a):X[pos(t,j),col]=-fmpq(h[t],h[-1])
            if j+1<b:Y[pos(i,j+1),col]=1
            else:
                for t in range(b):Y[pos(i,t),col]=-fmpq(k[t],k[-1])
    v0=fmpq_mat(N,1);v0[0,0]=1
    for c in range(1,N*(N-1)//2+2):
        M=X+c*Y;v=v0; basis=fmpq_mat(N,N)
        for j in range(N):
            for i in range(N):basis[i,j]=v[i,0]
            v=M*v
        if basis.rank()!=N:continue
        rhs=fmpq_mat(N,2)
        for i in range(N):rhs[i,0]=X[i,0];rhs[i,1]=v[i,0]
        sol=basis.solve(rhs);x=fmpq_poly([sol[i,0] for i in range(N)]);y=(T-x)/c
        m=fmpq_poly([-sol[i,1] for i in range(N)]+[1]);assert not m.gcd(m.derivative()).degree()
        for H,e in m.factor()[1]:
            assert e==1
            yield H,x%H,y%H
        return
    raise AssertionError('no separating linear form')


def coeffcode(p):return tuple(str(v) for v in p.coeffs())


def exact_pairs(E,pairs,bound):
    stats=Counter();risk=[];orb=[]
    for (h,k),indices in pairs.items():
        values=[]
        for H,X,Y in orbit_fields(h,k):
            stats['number_fields']+=1
            xp=[fmpq_poly([1])];yp=xp[:]
            for i in range(max(i for i,j in E)):xp.append(xp[-1]*X%H)
            for j in range(max(j for i,j in E)):yp.append(yp[-1]*Y%H)
            v=[xp[i]*yp[j]%H for i,j in E]
            if len({coeffcode(p) for p in v})<len(v):stats['collapsed_orbits']+=1;continue
            s=len({coeffcode(i+j) for i,j in combinations_with_replacement(v,2)})
            d=len({coeffcode(i-j) for i in v for j in v})
            if s-d<=bound:stats['negative_field_orbits']+=1;continue
            number=(trace_query(H,fmpq_poly([1]))+trace_query(H,X)+trace_query(H,Y)+trace_query(H,X*Y%H))
            assert number>=0 and number%4==0
            values.append([s,d,number//4]);stats['positivity_tests']+=1
            if number:risk.append([list(h),list(k),coeffcode(H),coeffcode(X),coeffcode(Y),s,d,number//4])
        orb.append([list(h),list(k),indices,values])
    return stats,risk,orb


