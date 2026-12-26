"""Exact basis coordinates for the products in Bundschuh--Vaananen, Problem 1.4.

python cyclotomic_products.py --radix 4 1 2 3 4
python cyclotomic_products.py --check
All input indices are positive. A dictionary {n:a} denotes a product of
the named factors, raised to exponents a. The independent variables in
basis_F are F[d,n] with d not dividing n; phi denotes the normalized Phi_n(z).
"""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt
import json
from check_roots import cyclotomic, echelon


@lru_cache(None)
def divisors(n):
    low = [i for i in range(1, isqrt(n)+1) if n % i == 0]
    return sorted(set(low + [n//i for i in low]))


@lru_cache(None)
def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(k) for k in divisors(n) if k != n)


def add(target, source, scale=1):
    for key, count in source.items():
        target[key] += scale * count
        if not target[key]:
            del target[key]


def inverse_orders(d, n):
    return sorted(d*n//k for k in divisors(d) if gcd(k, n) == 1)


@lru_cache(None)
def in_basis(d, ell):
    if ell % d:
        return {ell: 1}, {}
    n = ell//d
    basis, scalars = (Counter(row) for row in in_basis(d, n))
    add(scalars, {n: -1})
    for j in inverse_orders(d, n):
        if j != ell:
            assert j % d
            add(basis, {j: -1})
    return dict(sorted(basis.items())), dict(sorted(scalars.items()))


def in_g(d, ell):
    """Independent basis g(z^m); rational factors expressed in 1-z^e."""
    exponents, prefactors = Counter(), Counter()
    for e in divisors(ell):
        weight = mobius(ell//e)
        if not weight:
            continue
        m = e
        while m % d == 0:
            m //= d
            add(prefactors, {m: -weight})
        add(exponents, {m: weight})
    return exponents, prefactors


def analyze(d, indices):
    if d < 2 or any(i < 1 for i in indices):
        raise ValueError("radix >= 2 and strictly positive indices required")
    columns = [in_basis(d, i) for i in indices]
    keys = sorted(set(k for v, _ in columns for k in v))
    rows = [[v.get(k, 0) for k in keys] for v, _ in columns]
    return {"radix": d, "indices": indices, "transcendence_degree": len(echelon(rows)),
            "coordinates": [{"basis_F": a, "phi": b} for a, b in columns]}


def times(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def phi(n):
    return [1, -1] if n == 1 else list(cyclotomic(n))


def check():
    poly_count = 0
    coord_count = 0
    prefix_count = 0
    for d in range(2, 19):
        for n in range(1, 18):
            expanded = [0]*(d*(len(phi(n))-1)+1)
            expanded[::d] = phi(n)
            product = [1]
            L = inverse_orders(d, n)
            assert L == [k for k in range(1, d*n+1) if k//gcd(k,d) == n]
            for j in L:
                product = times(product, phi(j))
            assert product == expanded
            poly_count += 1
        for ell in range(1, 81):
            b, v = in_basis(d, ell)
            x, y = Counter(), Counter()
            for j, c in b.items():
                xj, yj = in_g(d, j)
                add(x, xj, c)
                add(y, yj, c)
            for j, c in v.items():
                add(y, {e: mobius(j//e) for e in divisors(j)}, c)
            assert (x, y) == in_g(d, ell)
            coord_count += 1
        for size in [1, 2, 4, 7, 10, 15, 20, 31, 50]:
            got = analyze(d, list(range(1, size+1)))
            assert got["transcendence_degree"] == size-size//d
            prefix_count += 1
        b, v = Counter(), Counter()
        for j in divisors(d):
            if j > 1:
                bj, vj = in_basis(d, j)
                add(b, bj)
                add(v, vj)
        assert b == {} and v == {1: -1}
    return {"exact_polynomial_compositions": poly_count, "coordinate_checks": coord_count,
            "prefix_ranks": prefix_count, "radices": list(range(2, 19)),
            "checked": "composition, Mobius coordinates, telescoping, and prefix ranks"}


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--radix", type=int)
    parser.add_argument("indices", nargs="*", type=int)
    opt = parser.parse_args()
    if not opt.check and (opt.radix is None or not opt.indices):
        parser.error("provide --check or --radix d followed by indices")
    output = check() if opt.check else analyze(opt.radix, opt.indices)
    print(json.dumps(output, indent=2, sort_keys=True))
