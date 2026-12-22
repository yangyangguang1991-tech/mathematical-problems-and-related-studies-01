"""Enumerate the five positive binomial-branch models. Requires python-flint."""

import argparse
import hashlib
import itertools
import json
import math
from collections import defaultdict
from functools import lru_cache
from pathlib import Path

from flint import fmpz_poly


MODEL_INPUTS = {
    "216": (2,3,4,6,8,9,27,32,72,96,108,144,216),
    "2": (2,3,4,6,8,9,27,32,72,96,108,144,216,288),
    "3": (3,4,6,8,9,12,27,32,96,108,144,216,288),
    "4": (3,4,6,8,9,16,27,64,72,108,144,192,216,288),
    "5": (12,27,36,96,108,144,162,243,648,864,1944),
}


def exponents(n):
    e = []
    for p in (2, 3):
        k = 0
        while n % p == 0:
            n //= p
            k += 1
        e.append(k)
    assert n == 1
    return tuple(e)


def directions(points):
    ans = set()
    for (u,v),(w,z) in itertools.combinations(points, 2):
        a,b = v-z, w-u
        g = math.gcd(a,b)
        a,b = a//g,b//g
        if a < 0 or (a == 0 and b < 0):
            a,b = -a,-b
        ans.add((a,b))
    return sorted(ans)


@lru_cache(None)
def root_factor(j, k, l):
    # 1 + T^l - T^j - T^k, 0<j<=k<l and l != j+k.
    coeff = [0]*(l+1)
    coeff[0] = coeff[l] = 1
    coeff[j] -= 1
    coeff[k] -= 1
    raw = fmpz_poly(coeff)
    content,factors = raw.factor()
    rebuilt = fmpz_poly([content])
    retained = []
    for factor, power in factors:
        rebuilt *= factor**power
        c = tuple(map(int, factor.coeffs()))
        assert c[-1] > 0 and c[0] != 0
        if c[0] < 0 and c != (-1,1):
            retained.append(c)
            assert power == 1
    assert rebuilt == raw and len(retained) == 1
    f, = retained
    assert (sum(f) > 0) == (l > j+k) and sum(f) != 0
    assert f[0] == -1 and f[-1] == 1
    return f


def counts_union(m, equations):
    sums=[(a,b) for a in range(m) for b in range(a,m)]
    diffs=[(a,b) for a in range(m) for b in range(m) if a!=b]
    S={v:v for v in sums}
    D={v:v for v in diffs}
    def find(tab,v):
        while tab[v] != v:
            v=tab[v]
        return v
    def join(tab,v,w):
        tab[find(tab,v)]=find(tab,w)
    for i,j,k,l in equations:
        join(S,(i,l),(j,k))
        for a,b in ((j,k),(k,j)):
            join(D,(i,a),(b,l))
            join(D,(a,i),(l,b))
    return sum(k==v for k,v in S.items()), 1+sum(k==v for k,v in D.items())


def counts_in_number_field(h, f):
    # In Q[T]/(f), obtain coefficient vectors for a^H T^u, a=lc(f).
    a,degree,H = f[-1],len(f)-1,h[-1]
    r=[1]+[0]*(degree-1)
    needed=set(h)
    rows=[]
    for u in range(H+1):
        if u in needed:
            scale=a**(H-u)
            rows.append([x*scale for x in r])
        top=r[-1]
        r=[-top*f[0]]+[a*r[j-1]-top*f[j] for j in range(1,degree)]
    # Evaluation at this integer is injective on sums and differences of
    # any two rows: comparing two buckets gives coefficients of size <base.
    base=4*max(abs(w) for row in rows for w in row)+1
    vals=[]
    for row in rows:
        value=0
        for w in reversed(row):
            value=value*base+w
        vals.append(value)
    assert len(set(vals))==len(h)
    return (len({a+b for i,a in enumerate(vals) for b in vals[i:]}),
            len({a-b for a in vals for b in vals}))


@lru_cache(None)
def branch(h):
    grouped=defaultdict(list)
    m=len(h)
    for i in range(m):
        for j in range(i+1,m):
            for k in range(j,m):
                for l in range(k+1,m):
                    u,v,w=h[j]-h[i],h[k]-h[i],h[l]-h[i]
                    if w!=u+v:
                        grouped[root_factor(u,v,w)].append((i,j,k,l))
    data=[]
    for f,eq in grouped.items():
        sd=counts_union(m,eq)
        assert sd==counts_in_number_field(h,f)
        data.append((f,*sd))
    S0=m*(m+1)//2
    D0=1+m*(m-1)
    products=len({a+b for a in h for b in h})
    quotients=len({a-b for a in h for b in h})
    return (S0,D0,products,quotients,sum(map(len,grouped.values())),data)


def run(out, check_source):
    provisional=[]
    factors=set()
    for name,inputs in MODEL_INPUTS.items():
        points=list(map(exponents,inputs))
        if check_source:
            file='model216.json' if name=='216' else 'model_group_'+name+'.json'
            source=json.loads((check_source/file).read_text(encoding='utf-8-sig'))
            assert source['input']==list(inputs)
            assert source['exponents']==list(map(list,points))
        rows=[]
        for a,b in directions(points):
            raw=[a*i+b*j for i,j in points]
            h=tuple(sorted({u-min(raw) for u in raw}))
            S,D,P,Q,neq,detail=branch(h)
            factors.update(f for f,_,_ in detail)
            rows.append((a,b,h,S,D,P,Q,neq,detail))
        provisional.append((name,inputs,rows))
        print("model",name,"branches",len(rows),"cumulative factors",len(factors),flush=True)
    ordered=sorted(factors,key=lambda f:(len(f),f))
    ids={f:i for i,f in enumerate(ordered)}
    full={'factor_coefficients_low_to_high':ordered,
          'root_side':['below_1' if sum(f)>0 else 'above_1' for f in ordered],
          'models':{}}
    summaries={}
    for name,inputs,rows in provisional:
        details=[]
        summary=[]
        for a,b,h,S,D,P,Q,neq,data in rows:
            vals=sorted((ids[f],s,d) for f,s,d in data)
            best=max([S-D]+[s-d for _,s,d in vals])
            winners=[i for i,s,d in vals if s-d==best]
            positive=[i for i,s,d in vals if s>d]
            generic_wins=(S-D==best)
            common={'direction':[a,b],'exponents':h,'generic_sum_diff':[S,D],
                    'product_quotient':[P,Q],'positive_root_equations':neq,
                    'distinct_special_roots':len(vals),'max_gap_nonunit':best,
                    'max_gap_all':max(best,0),'generic_attains_max':generic_wins,
                    'maximizing_root_ids':winners,'positive_root_ids':positive,
                    'simultaneous_root_ids':positive if P>Q else []}
            summary.append(common)
            details.append({'direction':[a,b],'root_id_sum_diff':vals})
        full['models'][name]={'input':inputs,'branches':details}
        summaries[name]=summary
        print("summary",name,"branches",len(summary),"max away from 1",
              max(r['max_gap_nonunit'] for r in summary),
              "MSTD pairs",sum(len(r['positive_root_ids']) for r in summary),
              "MSTD+MPTQ pairs",sum(len(r['simultaneous_root_ids']) for r in summary),
              flush=True)
    out.mkdir(parents=True,exist_ok=True)
    packed=json.dumps(full,sort_keys=True,separators=(',',':')).encode('ascii')
    child=out/'rankone_roots.json'
    child.write_bytes(packed)
    result={'root_table':child.name,'uncompressed_table_sha256':hashlib.sha256(packed).hexdigest(),
            'distinct_global_special_roots':len(ordered),
            'distinct_sparse_polynomials_factored':root_factor.cache_info().currsize,
            'distinct_projected_exponent_sets':branch.cache_info().currsize,'models':summaries}
    path=out/'rankone_results.json'
    path.write_text(json.dumps(result,indent=2)+'\n',encoding='ascii')
    print("finished",result['distinct_global_special_roots'],result['uncompressed_table_sha256'])


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--check-source',type=Path)
    args=p.parse_args()
    run(args.out,args.check_source)
