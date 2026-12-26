"""Resolve the remaining projected abscissae by exact arithmetic over Q[x]/h."""
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import argparse
import json

from flint import fmpq, fmpq_poly
from project import HERE, family, factor_signature
from rational_models import counts_with_relations


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


class Fiber:
    """Polynomials in Y, stored in ascending order with coefficients in Q[X]/h."""
    def __init__(self,h):
        self.h=fmpq_poly(list(h))
        self.one=fmpq_poly([1])
        self.x=fmpq_poly([0,1])%self.h
        self.powers=[self.one]

    def power(self,n):
        while len(self.powers)<=n:
            self.powers.append(self.powers[-1]*self.x%self.h)
        return self.powers[n]

    def specialize(self,terms):
        degree=max(j for (i,j),value in terms)
        a=[fmpq_poly() for _ in range(degree+1)]
        for (i,j),value in terms:
            a[j]=a[j]+value*self.power(i)
        return trim(a)

    def monic(self,a):
        if not a or a[-1]==1:
            return a[:]
        d,v,_=a[-1].xgcd(self.h)
        assert d==1
        return [t*v%self.h for t in a]

    def divide_monic(self,a,b):
        assert b and b[-1]==1
        rem=a[:]
        quot=[fmpq_poly() for _ in range(max(0,len(a)-len(b)+1))]
        while len(rem)>=len(b):
            k=len(rem)-len(b)
            c=rem.pop()
            quot[k]=c
            if c:
                for j,v in enumerate(b[:-1]):
                    if v:
                        rem[k+j]=rem[k+j]-(c*v%self.h)
            trim(rem)
        return trim(quot),rem

    def gcd(self,a,b):
        while b:
            b=self.monic(b)
            a,b=b,self.divide_monic(a,b)[1]
        return self.monic(a)

    def quotient(self,a,b):
        q,r=self.divide_monic(a,b)
        assert not r
        return q

    def squarefree(self,a):
        a=self.monic(a)
        derivative=[i*v for i,v in enumerate(a) if i]
        return self.quotient(a,self.gcd(a,derivative))

    def discard_zeros(self,a,p):
        return self.quotient(a,self.gcd(a,p))

    def sturm(self,a):
        seq=[a,[i*v for i,v in enumerate(a) if i]]
        while seq[-1]:
            r=self.divide_monic(seq[-2],self.monic(seq[-1]))[1]
            seq.append([-v for v in r])
        return seq[:-1]


def variations(signs):
    nonzero=[s for s in signs if s]
    return sum(a!=b for a,b in zip(nonzero,nonzero[1:]))


def sign(v):
    return int(v>0)-int(v<0)


def rational_sturm(h):
    seq=[h,h.derivative()]
    while seq[-1]:
        seq.append(-(seq[-2]%seq[-1]))
    return seq[:-1]


def positive_abscissae(h):
    if h.degree()==1:
        x=-h[0]/h[1]
        return [[x,x]] if x>0 else []
    r=fmpq(2+max(int(abs(c/h.leading_coefficient())) for c in h.coeffs()))
    seq=rational_sturm(h)
    def variation(x):
        return variations(sign(f(x)) for f in seq)
    zero=fmpq(0)
    stack=[(zero,r,variation(zero),variation(r))]
    roots=[]
    while stack:
        a,b,va,vb=stack.pop()
        if va-vb==1:
            roots.append([a,b])
        elif va>vb:
            m=(a+b)/2
            vm=variation(m)
            stack.extend([(a,m,va,vm),(m,b,vm,vb)])
    return sorted(roots)


def sign_at(a,h,bracket):
    if not a:
        return 0
    if a.degree()==0:
        return sign(a[0])
    l,r=bracket
    if l==r:
        return sign(a(l))
    # h is irreducible of degree >=2 and has a unique (simple) zero in [l,r].
    while True:
        low=high=fmpq(0)
        for c in reversed(a.coeffs()):
            products=(l*low,l*high,r*low,r*high)
            low,high=min(products)+c,max(products)+c
        if low>0 or high<0:
            bracket[:]=[l,r]
            return 1 if low>0 else -1
        m=(l+r)/2
        if sign(h(l))!=sign(h(m)):
            r=m
        else:
            l=m


def real_count(K,block):
    seq=K.sturm(block)
    total=0
    for br in positive_abscissae(K.h):
        at_zero=variations(sign_at(row[0],K.h,br) for row in seq)
        at_infinity=variations(sign_at(row[-1],K.h,br) for row in seq)
        assert at_zero>=at_infinity
        total+=at_zero-at_infinity
    return total


def split(K,a,conditions):
    parts=[(a,())]
    for j,polynomial in conditions:
        new=[]
        for block,true in parts:
            common=K.gcd(block,polynomial)
            if len(common)>1:
                new.append((common,true+(j,)))
            if len(common)<len(block):
                new.append((K.quotient(block,common),true))
        parts=new
    return parts


def encode(block):
    return [[str(v) for v in c.coeffs()] for c in block]


def product_relations(E):
    sums={(a+c,b+d) for a,b in E for c,d in E}
    diffs={(a-c,b-d) for a,b in E for c,d in E}
    directions=set()
    for image in (sums,diffs):
        for (a,b),(c,d) in combinations(sorted(image),2):
            u,v=c-a,d-b
            divisor=gcd(u,v)
            directions.add((u//divisor,v//divisor))
    return (len(sums),len(diffs)),sorted(directions)


def product_cells(K,cell,E,generic,directions,count_real):
    conditions=[]
    for u,v in directions:
        # For positive coordinates all positive multiples have the same zero set.
        eq=(((max(u,0),max(v,0)),1),((max(-u,0),max(-v,0)),-1))
        conditions.append(((u,v),K.specialize(eq)))
    for part,active in split(K,cell,conditions):
        number=count_real(K,part)
        if not number:
            continue
        assert len(active)<=1  # Two primitive independent relations force (1,1).
        if active:
            u,v=active[0]
            powers={v*i-u*j for i,j in E}
            assert len(powers)==len(E)
            p=len({a+b for a in powers for b in powers})
            q=len({a-b for a in powers for b in powers})
        else:
            p,q=generic
        yield dict(y_over_x=encode(part),product_direction=list(active[0]) if active else None,
                   products=p,quotients=q,positive_real_pairs=number)


def resolve(source):
    record=json.loads(source.read_bytes())
    group=record['group']
    E,F,V=family(group)
    assert record['component_signature']==factor_signature(F)
    n=len(E)
    generic_product,directions=product_relations(E)
    differences=[((a,1),(b,-1)) for a,b in combinations(E,2)]
    stats=Counter()
    real=[]
    sturm={}
    def count_real(K,block):
        label=(tuple(int(x) for x in K.h.coeffs()),tuple(tuple(row) for row in encode(block)))
        if label not in sturm:
            sturm[label]=real_count(K,block)
        return sturm[label]
    for i,coeff,indices,smax,dmin in record['survivors']:
        h=tuple(coeff)
        K=Fiber(h)
        key,_,always=F[i]
        f=K.specialize(key)
        assert f
        block=K.squarefree(f)
        if len(block)<=1:
            stats['constant_specialization']+=1
            continue
        block=K.discard_zeros(block,[fmpq_poly(),K.one])
        for eq in differences:
            if len(block)<=1:
                break
            block=K.discard_zeros(block,K.specialize(eq))
        if len(block)<=1:
            stats['all_roots_zero_or_collapsed']+=1
            continue
        required=list(always)+list(V.get(h,()))
        cases=split(K,block,((j,K.specialize(F[j][0])) for j in indices))
        stats['patterns']+=len(cases)
        for cell,js in cases:
            equal=set(required)
            for j in js:
                equal.update(F[j][2])
            S,D=counts_with_relations(n,equal)
            if S-D<=record['bound']:
                stats['gap_excluded']+=1
                continue
            # All earlier nonvertical factors are nonzero at points assigned to i.
            for earlier,_,_ in F[:i]:
                cell=K.discard_zeros(cell,K.specialize(earlier))
                if len(cell)<=1:
                    break
            if len(cell)<=1:
                stats['earlier_factor']+=1
                continue
            count=count_real(K,cell)
            if not count:
                stats['no_positive_real_pair']+=1
                continue
            pieces=list(product_cells(K,cell,E,generic_product,directions,count_real))
            assert sum(row['positive_real_pairs'] for row in pieces)==count
            for row in pieces:
                real.append(dict(first=i,x=list(h),extra=list(js),sums=S,differences=D,**row))
    return dict(group=group,start=record['start'],stop=record['stop'],bound=record['bound'],
                projected_fibers=len(record['survivors']),stats=dict(stats),above_bound=real,
                real_root_tests=[[h,block,count] for (h,block),count in sturm.items()])


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('projection',type=Path)
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    result=resolve(args.projection)
    dest=args.output or HERE/f"fibers_{result['group']}.json"
    dest.write_text(json.dumps(result,indent=2)+'\n',encoding='utf8')
    print('group',result['group'],result['stats'],'above bound',len(result['above_bound']))
