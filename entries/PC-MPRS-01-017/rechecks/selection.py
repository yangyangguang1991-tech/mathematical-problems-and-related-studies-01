"""Finite checks for the support truncation, product measure and completion count."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm, prod


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n)+1))


def factors(n):
    d = 2
    while d*d <= n:
        while n % d == 0:
            yield d
            n //= d
        d += 1
    if n > 1:
        yield n


def subsets(seq):
    for i in range(len(seq)+1):
        yield from combinations(seq, i)


def support():
    # Replace logarithms by integer labels and keep inverse first powers.
    primes = [p for p in range(2, 5001) if prime(p)]
    pool = primes[:10]
    pred = {p: set(factors(p-1)) for p in primes}
    total = 0
    for s in subsets(pool):
        s = set(s)
        sel = [p for p in primes if pred[p] <= s]
        for z in (5, 11, 17):
            if len(s) > sum(q <= z for q in pool):
                continue
            B = prod(Fraction(q, q-1) for q in s)
            assert B <= prod(Fraction(q, q-1) for q in pool if q <= z)
            H = 1
            forbidden = []
            for q in s:
                if q > 2*z:
                    forbidden.append(q)
                elif q*q > z:
                    forbidden.append(q*q)
                    H *= q
                else:
                    v = q
                    while v*q <= 5000:
                        v *= q
                    H *= v
            removed = {p for p in sel if H % (p-1)}
            assert removed == {p for p in sel if any((p-1) % v == 0 for v in forbidden)}
            assert sum(Fraction(1, p) for p in removed) <= B*sum(Fraction(1, v) for v in forbidden)
            for k in (2, 3, 5):
                weights = sorted(Fraction(p.bit_length(), p) for p in sel)
                assert k*sum(weights[:len(sel)//k]) <= sum(weights)
            total += 1
    print("Support and truncation cases", total)


def distribution():
    B = [p for p in range(3, 44) if prime(p)]
    for power in (1, 2, 3):
        weights = {p: Fraction(1, 1+p**power) for p in B}
        Z = prod(1+Fraction(1, p**power) for p in B)
        mean = sum(p.bit_length()*weights[p] for p in B)
        var = sum(p.bit_length()**2*weights[p]*(1-weights[p]) for p in B)
        mass = Counter()
        for chosen in subsets(B):
            prob = prod(w if p in chosen else 1-w for p, w in weights.items())
            assert prob == Fraction(1, prod(chosen)**power)/Z
            mass[sum(p.bit_length() for p in chosen)] += prob
        assert sum(mass.values()) == 1
        assert sum(x*v for x, v in mass.items()) == mean
        assert sum((x-mean)**2*v for x, v in mass.items()) == var
        assert var <= max(p.bit_length() for p in B)*mean
    print("Exact product probabilities", 3*2**len(B))


def complete():
    # All choices here have p-1 dividing M, and the pairs lie above the reserve.
    res = [p for p in range(3, 100) if prime(p)]
    pairs = [(101, 103), (107, 109), (113, 127)]
    H = lcm(*(p-1 for p in res))
    M = lcm(H, *(p-1 for pair in pairs for p in pair))
    res = [p for p in res if gcd(p, M) == 1]
    assert all(gcd(q, M) == 1 for pair in pairs for q in pair)
    checks = 0
    for r in range(min(6, len(res))+1):
        if comb(len(res), r)*2**len(pairs) > 500000:
            break
        # Compute the coefficients in the group ring, truncated at degree r.
        rows = [Counter() for _ in range(r+1)]
        rows[0][1] = 1
        for q in res:
            for i in range(r, 0, -1):
                for t, v in rows[i-1].items():
                    rows[i][q*t % M] += v
        counts = rows[r]
        for pair in pairs:
            new = Counter()
            for q in pair:
                for t, v in counts.items():
                    new[t*q % M] += v
            counts = new
        direct = {prod(c)*prod(b) for c in combinations(res, r) for b in product(*pairs)}
        assert len(direct) == comb(len(res), r)*2**len(pairs)
        assert Counter(k % M for k in direct) == counts
        checks += len(direct)
    assert checks > 1000
    print("Products checked after deleting nonunits", checks)


if __name__ == "__main__":
    support()
    distribution()
    complete()
