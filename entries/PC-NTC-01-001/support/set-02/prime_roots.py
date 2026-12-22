"""Classify translates of integer additive models in characteristic zero and p>47.

Standard Python 3.10+. Reconstructs every possible reduction merging two
distinct rational product collisions. The small-prime check uses SmallPrime.cs.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from math import gcd, isqrt
from pathlib import Path
import json
import sys

EIGHT = (0, 2, 3, 4, 7, 11, 12, 14)
NINE = (
    (0, 1, 2, 4, 5, 9, 12, 13, 14),
    (0, 1, 2, 4, 7, 8, 12, 14, 15),
    (0, 2, 3, 4, 7, 9, 13, 14, 16),
    (0, 2, 3, 4, 7, 11, 12, 14, 16),
    (0, 2, 3, 4, 7, 11, 15, 16, 18),
    (0, 2, 4, 8, 9, 10, 15, 17, 19),
    (0, 4, 6, 7, 8, 14, 15, 17, 21),
    (0, 4, 6, 8, 11, 14, 19, 21, 25),
    (0, 5, 6, 9, 10, 13, 16, 17, 22),
)

def real_gaps(model, roots):
    n = len(model)
    generic = n*(n+1)//2 - (n*(n-1)+1)
    all_max = one_sign_max = generic
    valid = 0
    for a,b in roots:
        values = [a+b*e for e in model]
        if 0 in values:
            continue
        valid += 1
        products = {x*y for x,y in combinations_with_replacement(values,2)}
        quotients = {Fraction(x,y) for x in values for y in values}
        gap = len(products)-len(quotients)
        all_max = max(all_max,gap)
        if min(values)*max(values)>0:
            one_sign_max = max(one_sign_max,gap)
    return {"valid_roots":valid,"max_gap":all_max,"one_sign_max":one_sign_max}

def roots_of(model):
    lines = [(u+v,u*v) for u,v in combinations_with_replacement(model,2)]
    crossings = {Fraction(d-b,a-c) for (a,b),(c,d) in combinations(lines,2) if a!=c}
    return sorted((r.numerator,r.denominator) for r in crossings)

@lru_cache(None)
def large_prime_factors(n):
    factors=[]
    for d in range(2,isqrt(n)+1):
        if d*d>n: break
        if n%d: continue
        if d>47: factors.append(d)
        while n%d==0: n//=d
    if n>47: factors.append(n)
    return factors

@lru_cache(None)
def inverse(b,p):
    return pow(b,-1,p)

def check_model(model):
    roots = roots_of(model)
    char0 = real_gaps(model,roots)
    assert char0["max_gap"]<0
    merged = set()
    max_det = 0
    for (a,b),(c,d) in combinations(roots,2):
        det = abs(a*d-b*c)
        assert 0<det<=4*max(model)**3
        max_det=max(max_det,det)
        for p in large_prime_factors(det):
            merged.add((p,(a*inverse(b,p))%p))
    candidates=[]
    valid=0
    for p,t in sorted(merged):
        v=[(t+e)%p for e in model]
        if 0 in v: continue
        valid+=1
        products={x*y%p for x,y in combinations_with_replacement(v,2)}
        inv=[inverse(x,p) for x in v]
        quotients={x*z%p for x in v for z in inv}
        if len(products)<=len(quotients): continue
        sums={(x+y)%p for x,y in combinations_with_replacement(v,2)}
        differences={(x-y)%p for x in v for y in v}
        if len(sums)>len(differences):
            candidates.append([p,t,v,len(sums),len(differences),len(products),len(quotients)])
    return {"model":model,"rational_roots":len(roots),"char0":char0,
            "max_cross_determinant":max_det,"merged_residues":len(merged),
            "valid_merged_residues":valid,"joint_large_prime":candidates}

def main():
    results=[check_model(model) for model in (EIGHT,)+NINE]
    assert all(not r["joint_large_prime"] for r in results)
    report=json.dumps(results,indent=2)+"\n"
    if sys.argv[1:]==["--save"]:
        Path(__file__).with_name("prime_roots.json").write_text(report,encoding="utf-8")
    else:
        expected=json.loads(Path(__file__).with_name("prime_roots.json").read_text(encoding="utf-8"))
        assert json.loads(report)==expected
    print(f"{len(results)} additive models, "
          f"{sum(r['valid_merged_residues'] for r in results)} nonzero merged translates checked; "
          "no joint examples in characteristic zero or at primes above 47.")

if __name__=="__main__":
    main()
