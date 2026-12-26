"""Exact finite part of the integer-coordinate-sum theorem. Standard Python 3.9+."""

import json
from math import gcd, isqrt, prod
from pathlib import Path


def primes_below(bound):
    return [n for n in range(2,bound)
            if all(n % d for d in range(2,isqrt(n)+1))]


def invariant_interval(q):
    """Find any allowed interval stabilized by z -> k/z for square k modulo prime q."""
    low = max(1,(q-1)//7)
    high = min(q-1,q-(q-1)//7)
    inverses = [0]+[pow(x,-1,q) for x in range(1,q)]
    for root in range(1,(q+1)//2):
        square = root*root % q
        permutation = [(square*i) % q for i in inverses]
        # Every interval of at least 2h consecutive positions contains a whole aligned
        # h-block. If each such block has image span >= high, none is in a stable interval.
        h = max(1,low//2)
        if low >= 2:
            for left in range(1,q-h+1,h):
                block = permutation[left:left+h]
                if max(block)-min(block) < high:
                    break
            else:
                continue
        for left in range(1,q-low+1):
            largest_right = min(q-1,left+high-1)
            largest_image = 0
            for right in range(left,largest_right+1):
                z = permutation[right]
                if z < left or z > largest_right:
                    break
                if z > largest_image:
                    largest_image = z
                if right-left+1 >= low and largest_image <= right:
                    # A permutation mapping the whole interval into itself maps it onto itself.
                    assert set(permutation[left:right+1]) == set(range(left,right+1))
                    return [square,left,right]
    return None


def witness_valid(c,w):
    x,y,u,v = w
    return (all(0<j<c for j in w) and (x*y-1)%c==0 and (u*v-1)%c==0
            and abs(x+y-u-v)==c)


def raw_witness(c):
    sums = {}
    for x in range(1,c):
        if gcd(x,c) != 1:
            continue
        y = pow(x,-1,c)
        s = x+y
        old = sums.get(s % c)
        if old and old[0]+old[1] != s:
            return [old[0],old[1],x,y]
        sums[s % c] = (x,y)
    return None


def crossed_witness(factors):
    c = prod(factors)
    large = [q for q in factors if q>=5]
    for q in reversed(large):
        r = c//q
        for p in large:
            if p == q:
                continue
            rest = r//p
            for residue in range(1,p):
                # a=1 modulo rest and a=residue modulo p
                a = 1+rest*((residue-1)*pow(rest,-1,p) % p)
                b = pow(a,-1,r)
                shift = (b-a)*pow(q,-1,r) % r
                if not shift:
                    continue
                for x in range(a,c,r):
                    if x % q == 0:
                        continue
                    u = (x+shift*q) % c
                    w = [x,pow(x,-1,c),u,pow(u,-1,c)]
                    if witness_valid(c,w):
                        return w
    return raw_witness(c)


def run():
    primes = [p for p in primes_below(2000) if p>=5]
    survivors = {}
    for q in primes:
        arc = invariant_interval(q)
        if arc:
            survivors[q] = arc
    assert list(survivors) == [5,7,11,13,17,19,23,31,41]
    candidates = [2,3,*survivors.keys()]
    missing = []
    witnesses = []
    for mask in range(1<<len(candidates)):
        factors = [p for i,p in enumerate(candidates) if mask & (1<<i)]
        if sum(p>=5 for p in factors)<2:
            continue
        c = prod(factors)
        w = crossed_witness(factors)
        if w is None:
            missing.append(c)
        else:
            assert witness_valid(c,w)
            witnesses.append([c,*w])
    assert sorted(missing)==[70,105,190,210] and len(witnesses)==2004
    return {"prime_bound_exclusive":2000,"number_of_primes_checked":len(primes),
            "prime_interval_witnesses":survivors,"squarefree_products":len(witnesses)+len(missing),
            "all_extra_exceptions":sorted(missing),"positive_witnesses":sorted(witnesses)}


def main():
    report=run()
    path=Path(__file__).resolve().parents[1]/"support"/"set-01"/"exception_certificate.json"
    assert json.loads(json.dumps(report))==json.loads(path.read_text(encoding="utf8"))
    print("Checked",report["number_of_primes_checked"],"primes and",
          report["squarefree_products"],"products; extra exceptions",report["all_extra_exceptions"])


if __name__ == "__main__":
    main()

