"""Two independent exact constructions for each normalized one-ray input.

Python 3.9+, standard library. Run directly to print the deterministic receipt.
Angles are rational turns; no numerical complex-root comparisons are used.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, lcm
from random import Random
import json


def echelon(rows):
    """Canonical nonzero rows of reduced echelon form over the rationals."""
    a = [list(map(Q, row)) for row in rows]
    if not a:
        return []
    top = 0
    for j in range(len(a[0])):
        chosen = next((i for i in range(top, len(a)) if a[i][j]), None)
        if chosen is None:
            continue
        a[top], a[chosen] = a[chosen], a[top]
        lead = a[top][j]
        a[top] = [x / lead for x in a[top]]
        for i, row in enumerate(a):
            if i != top and row[j]:
                c = row[j]
                a[i] = [x - c * y for x, y in zip(row, a[top])]
        top += 1
        if top == len(a):
            break
    return a[:top]


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def divide_monic(a, b):
    a = trim(list(a))
    q = [0] * max(0, (len(a) - len(b) + 1))
    while len(a) >= len(b):
        off = len(a) - len(b)
        c = a[-1]
        q[off] = c
        for k, x in enumerate(b):
            a[k + off] -= c * x
        trim(a)
    return q, a


@lru_cache(None)
def cyclotomic(n):
    a = [-1] + [0] * (n-1) + [1]
    for e in range(1, n):
        if n % e == 0:
            a, rem = divide_monic(a, cyclotomic(e))
            assert not rem
    return tuple(a)


@lru_cache(None)
def root_powers(n):
    phi = len(cyclotomic(n)) - 1
    vectors = []
    for j in range(n):
        _, r = divide_monic([0]*j + [1], cyclotomic(n))
        vectors.append(tuple(r + [0]*(phi-len(r))))
    return vectors


def order(d, n):
    t, z = 1, d % n
    while z != 1 % n:
        t, z = t + 1, z*d % n
    return t


def ranks_f(d, points, n, period):
    """Compare embedding-matrix rank to fixed-field span by Galois traces."""
    basis = root_powers(n)
    phi = len(basis[0])
    fixed_degree = phi // period
    answer = 0
    auto = [pow(d, j, n) for j in range(period)]
    for m in sorted({m for m, _ in points}):
        idx = [int(t*n) for e, t in points if e == m]
        # Columns of the cyclotomic matrix are expanded into Q-vectors
        # after applying it to each of the phi basis elements in each slot.
        cols = []
        for u in idx:
            for s in range(phi):
                cols.append(tuple(x for a in auto for x in basis[(u*a+s) % n]))
        r_numeric = len(echelon(cols))
        assert r_numeric % phi == 0
        # Trace(zeta^i), i=0,...,n-1 spans the whole fixed field over Q.
        cols = []
        for u in idx:
            for i in range(n):
                cols.append(tuple(sum(row) for row in zip(
                    *(basis[(u+i*a) % n] for a in auto))))
        r_span = len(echelon(cols))
        assert r_span % fixed_degree == 0
        assert r_span // fixed_degree == r_numeric // phi
        answer += r_numeric // phi
    return answer


def roots(m, angle):
    return {((Q(k) - angle) / m) % 1 for k in range(m)}


def gram(columns):
    return [[sum(x * b.get(t, 0) for t, x in a.items())
             for b in columns] for a in columns]


def direct(d, points):
    n = lcm(*(t.denominator for _, t in points))
    period = order(d, n)
    D = d**period
    assert all(m > 0 and m % d and gcd(t.denominator, d) == 1 for m, t in points)
    initial, full_product, scaled_residues = [], [], []
    for m, t in points:
        initial.append(Counter(roots(m, t)))
        g, h = Counter(), Counter()
        for j in range(period):
            w = d**j
            for angle in roots(m*w, (t*w) % 1):
                assert angle.denominator % D != 0
                g[angle] += 1
                # m times the normalized Laurent residue of the Lambert seed.
                h[angle] += Q(1, w)
        full_product.append(g)
        scaled_residues.append(h)
    C = []
    for m, t in points:
        row = []
        for k, u in points:
            e = gcd(m, k)
            row.append(e if (t*(k//e)-u*(m//e)).denominator == 1 else 0)
        C.append(row)
    assert C == gram(initial)
    space = echelon(C)
    assert space == echelon(gram(full_product)) == echelon(gram(scaled_residues))
    rf, rv = ranks_f(d, points, n, period), len(space)
    assert rf <= rv <= len(points)
    return rf, rv, len(set().union(*(set(c) for c in full_product)))


def cases():
    rng = Random(413912)
    for d in [2, 3, 4, 5, 6, 8, 9, 10, 12]:
        for n in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12]:
            if gcd(d, n) != 1 or d**(order(d, n)-1) > 150:
                continue
            ms = [i for i in range(1, 9) if i % d]
            for _ in range(3):
                yield d, [(rng.choice(ms), Q(rng.randrange(n), n))
                          for _ in range(rng.randint(2, 6))]
    for d in range(2, 13):
        for m in range(1, 5):
            if m % d:
                yield d, [(m, Q(0)), (m, Q(0)), (m*(d+1), Q(0))]
    for d in [2, 4, 5, 7, 8, 10]:
        yield d, [(1, Q(j, 3)) for j in range(3)]
    for d in [3, 5, 7, 9]:
        yield d, [(1, Q(0)), (1, Q(1, 2)), (2, Q(0))]


def main():
    count, layers, maximum, strict, degrees = 0, 0, 0, 0, set()
    for d, points in cases():
        rf, rv, size = direct(d, points)
        degrees.add(d)
        count += 1
        layers += len(points)
        maximum = max(maximum, size)
        strict += rf < rv
    for d, want in [(2, 8), (4, 7), (5, 8), (7, 7)]:
        rf, rv, _ = direct(d, [(1, Q(j, 3)) for j in range(3)])
        assert rf+2*rv == want
    rf, rv, _ = direct(3, [(1, Q(0)), (1, Q(1, 2)), (2, Q(0))])
    assert rf == rv == 2
    return {"cases": count, "normalized_columns": layers, "radices": sorted(degrees),
            "max_distinct_synchronized_roots": maximum, "strict_f_vs_v": strict,
            "checks": ["Gram by root enumeration", "Lambert and product kernel equality",
                       "cyclotomic versus fixed-field ranks", "composite-radix support",
                       "three-phase examples"], "arithmetic": "exact (stdlib)"}


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=2))
