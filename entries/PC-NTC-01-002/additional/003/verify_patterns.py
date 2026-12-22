"""Decide finite strict abundant/deficient patterns on an arithmetic progression.

Example:
  python verify_patterns.py --abundant 0,1,2 --deficient=-1,3 --modulus 2 --residue 1
With no arguments, run finite cross-checks and verify the sharp six-position obstruction.
"""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import isqrt
import json


def factor(n):
    result = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p = 3 if p == 2 else p + 2
    if n > 1:
        result[n] = 1
    return result


def value(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def abundance(p, e):
    power = p**e
    return Fraction(p*power-1, (p-1)*power)


def local_choices(p, fixed_exponent, residue, offsets):
    """A leaf fixes all valuations and is coordinatewise optimal on its branch."""
    forced = p**fixed_exponent
    initial = residue % forced
    live = tuple(d for d in offsets if (initial+d) % forced == 0)
    leaves = []
    pending = [(initial, forced, live)]
    max_modulus = forced * p**(1+(len(offsets)-1)//(p-1))
    while pending:
        x, modulus, active = pending.pop()
        if active:
            buckets = defaultdict(list)
            for d in active:
                buckets[((-d-x)//modulus) % p].append(d)
            if len(buckets) == p:
                for digit, members in buckets.items():
                    pending.append((x + digit*modulus, modulus*p, members))
                continue
            digit = next(i for i in range(len(buckets)+1) if i not in buckets)
            x += digit*modulus
            modulus *= p
        assert modulus <= max_modulus and all((x+d) % modulus for d in offsets)
        exponents = tuple(value(x+d, p) for d in offsets)
        leaves.append((x, modulus, exponents))
    assert 1 <= len(leaves) <= len(offsets)
    assert p <= len(offsets) or len(leaves) == 1
    return leaves


def decide(abundant, deficient, modulus=1, residue=0):
    if modulus < 1:
        raise ValueError("the progression modulus must be positive")
    if set(abundant) & set(deficient):
        return {"possible": False, "reason": "overlapping strict signs"}
    ds = tuple(sorted(set(deficient)))
    if not ds:
        return {"possible": True, "local_residues": []}
    factors = factor(modulus)
    primes = set(factors)
    primes.update(i for i in range(2, len(ds)+1) if all(i%j for j in range(2,isqrt(i)+1)))
    rows = []
    for p in sorted(primes):
        choices = local_choices(p, factors.get(p, 0), residue, ds)
        rows.append([(p, x, mod, tuple(abundance(p, e) for e in es)) for x, mod, es in choices])
    def extend(i, numerators, denominators, chosen):
        if i == len(rows):
            return list(chosen)
        for p,x,m,ratios in rows[i]:
            nums = [n*f.numerator for n,f in zip(numerators,ratios)]
            dens = [d*f.denominator for d,f in zip(denominators,ratios)]
            if any(n>=2*d for n,d in zip(nums,dens)):
                continue
            chosen.append((p,x,m))
            answer = extend(i+1,nums,dens,chosen)
            chosen.pop()
            if answer is not None:
                return answer
        return None
    answer = extend(0,[1]*len(ds),[1]*len(ds),[])
    if answer is not None:
        return {"possible": True, "local_residues": answer}
    return {"possible": False}


def self_check():
    # Independent comparison with every residue up to the worst possible local depth.
    compared = 0
    for ds in ((-1,), (0, 1), (-8, 0, 5), (-2, -1, 0, 2), (0, 1, 2, 3, 4)):
        for p in (2, 3, 5, 7):
            for f in (0, 1):
                fixed = p**f
                m = fixed * p**(1 + (len(ds)-1)//(p-1))
                for r in range(fixed):
                    leaves = {es for _, _, es in local_choices(p,f,r,ds)}
                    brute = {tuple(value(z+d,p) for d in ds) for z in range(r,m,fixed)
                             if all((z+d)%m for d in ds)}
                    assert leaves <= brute
                    assert all(any(all(x<=y for x,y in zip(a,b)) for a in leaves) for b in brute)
                    compared += 1
    sign_tests = 0
    for size in range(1,7):
        for ds in combinations(range(9),size):
            assert decide((), ds)["possible"] == (len({x % 6 for x in ds}) < 6)
            sign_tests += 1
    for n in (88,100):
        s = sum(d for d in range(1,n+1) if n%d == 0)
        assert s == {88:180,100:217}[n] and s > 2*n
    obstruction = (0,1,94,95,188,189)
    assert len({d%6 for d in obstruction}) == 6
    assert all(any(abs(a-b)==94 for b in obstruction) for a in obstruction)
    assert decide((),obstruction)["possible"] is False
    assert decide((0,1,2),(-1,3),2,1)["possible"] is True
    assert decide((),(0,),12,6)["possible"] is False
    assert decide((),(0,),12,2)["possible"] is True
    print(f"{compared} local enumerations, {sign_tests} patterns and the six-site obstruction verified.")


def offsets(s):
    return tuple(map(int, s.split(","))) if s else ()


if __name__ == "__main__":
    ap = ArgumentParser(description=__doc__)
    ap.add_argument("--abundant", type=offsets)
    ap.add_argument("--deficient", type=offsets)
    ap.add_argument("--modulus", type=int, default=1)
    ap.add_argument("--residue", type=int, default=0)
    opts = ap.parse_args()
    if opts.abundant is None and opts.deficient is None:
        self_check()
    else:
        print(json.dumps(decide(opts.abundant or (), opts.deficient or (), opts.modulus, opts.residue)))
