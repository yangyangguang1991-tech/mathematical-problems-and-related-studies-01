#!/usr/bin/env python3
"""Independent local audit for the first 28 entries of the Underwood CRT table.

Only Python's standard library is used. No imports from the primary counter.
Run with optional positional arguments WITNESS_JSON LOCAL_JSON.
"""
import argparse
import json
from collections import Counter
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_WITNESS = HERE.parent / "transition" / "witness.json"
DEFAULT_TABLE = HERE / "local.json"
ORDER = (
    892372051, 10584001, 8646751, 8443621, 7623211, 1619551, 1060201,
    968437, 937571, 737857, 54001, 40897, 35281, 61636457, 18553501,
    3690257, 1406443, 827, 339151, 299107, 78301, 2013761, 257, 22273,
    935988481, 23321, 15391, 16638751,
)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def unique_items(pairs):
    require(len(dict(pairs)) == len(pairs), "duplicate JSON key")
    return dict(pairs)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_items)


def prime_divisors(n):
    factors = []
    a = 2
    while a*a <= n:
        if n % a == 0:
            factors.append(a)
            while n % a == 0:
                n //= a
        a = 3 if a == 2 else a+2
    if n > 1:
        factors.append(n)
    return factors


def passes(p, t, exponent):
    """Right-to-left binary power of 2+X using X^2 = tX - 1."""
    a, b = 1, 0
    c, d = 2, 1
    while exponent:
        if exponent & 1:
            a, b = (a*c-b*d) % p, (a*d+b*c+t*b*d) % p
        c, d = (c*c-d*d) % p, ((2*c+t*d)*d) % p
        exponent >>= 1
    return (a, b) == ((5+2*t) % p, 0)


def pair_passes(p, y, n):
    return passes(p, y, n+1) and passes(p, -y, n+1)


def prime_field_generator(p, order):
    """Generator of the subgroup of F_p^* of given order."""
    require((p-1) % order == 0, f"{p}: invalid prime-field order")
    divisors = prime_divisors(order)
    for a in range(1, p):
        w = pow(a, (p-1)//order, p)
        if all(pow(w, order//ell, p) != 1 for ell in divisors):
            require(pow(w, order, p) == 1, f"{p}: wrong order")
            return w
    raise ArithmeticError(f"{p}: no generator")


def split_candidates(p, n):
    """Use both ratios, eliminating the common square root of y^2-4."""
    d = gcd(n+1, p-1)
    w = prime_field_generator(p, d)
    roots = {pow(w, j, p) for j in range(d)}
    require(len(roots) == d, f"{p}: split roots")
    # A ratio of -1 requires t=-4. A ratio of +1 is excluded.
    yield 4
    yield p-4
    params = {(w-1)*pow(w+1, -1, p) % p for w in roots - {1, p-1}}
    for u in params:
        for v in params:
            if (u+v) % p:
                yield 4*(v-u)*pow(u+v, -1, p) % p


def norm_ratio_candidates(p, m):
    """rho = (5+2y)/(5-2y), with (1+rho)^m = 10^m."""
    w = prime_field_generator(p, m)
    target = pow(10, m, p)
    rho = 1
    for _ in range(m):
        if rho != p-1 and pow(1+rho, m, p) == target:
            yield 5*(rho-1)*pow(2*(rho+1), -1, p) % p
        rho = rho*w % p
    require(rho == 1, f"{p}: incomplete norm ratio cycle")


def extension_power(p, h, a, b, exponent):
    """(a+b theta)^exponent, theta^2 = h."""
    c, d = 1, 0
    while exponent:
        if exponent & 1:
            c, d = (a*c+h*b*d) % p, (a*d+b*c) % p
        a, b = (a*a+h*b*b) % p, (2*a*b) % p
        exponent >>= 1
    return c, d


def square_root(p, v):
    """Cipolla for p = 1 mod 4, direct exponent for p = 3 mod 4."""
    if v == 0:
        return 0
    if p % 4 == 3:
        t = pow(v, (p+1)//4, p)
        return t if t*t % p == v else None
    if pow(v, (p-1)//2, p) != 1:
        return None
    for a in range(p):
        h = (a*a-v) % p
        if pow(h, (p-1)//2, p) == p-1:
            t, b = extension_power(p, h, a, 1, (p+1)//2)
            require(b == 0 and t*t % p == v, f"{p}: Cipolla")
            return t
    raise ArithmeticError(f"{p}: no Cipolla parameter")


def cayley_parameters(p, h, s):
    """Cayley images theta*(rho+1)/(rho-1) of rho^s=1, rho != 1."""
    require((p+1) % s == 0, f"{p}: invalid norm-one order")
    if s == 1:
        return set()
    divisors = prime_divisors(s)
    for c in range(p):
        inv = pow(c*c-h, -1, p)
        re, im = (c*c+h)*inv % p, 2*c*inv % p
        x, y = extension_power(p, h, re, im, (p+1)//s)
        if all(extension_power(p, h, x, y, s//ell) != (1, 0)
               for ell in divisors):
            require(extension_power(p, h, x, y, s) == (1, 0), f"{p}: wrong order")
            break
    else:
        raise ArithmeticError(f"{p}: no norm-one generator")
    params = set()
    a, b = 1, 0
    for _ in range(s-1):
        a, b = (a*x+h*b*y) % p, (a*y+b*x) % p
        params.add(h*b*pow(a-1, -1, p) % p)
    require(len(params) == s-1, f"{p}: missing Cayley images")
    return params


def cayley_candidates(p, s):
    """Use r=(a+theta)/(a-theta), with r and -r the two chosen roots."""
    h = next(j for j in range(2, p) if pow(j, (p-1)//2, p) == p-1)
    params = cayley_parameters(p, h, s)
    third = pow(3, -1, p)
    for q in params:
        t = square_root(p, (q*q+3*h) % p)
        if t is None:
            continue
        for sign in (1, -1):
            a = (q+sign*t)*third % p
            if a and (4*a-3*q) % p in params:
                yield 2*(a*a+h)*pow(a*a-h, -1, p) % p


def solutions(p, n, candidates, legendre):
    result = set()
    for y in set(candidates):
        if pow(y*y-4, (p-1)//2, p) == legendre % p and pair_passes(p, y, n):
            result.add(y)
    return result


def solve(p, n):
    m = gcd(n-1, p-1)
    g = gcd(n-p, p*p-1)
    require(g % m == 0, f"{p}: wrong gcd")
    s = g//m
    if m <= 2*s:
        method, candidates = "ratio", norm_ratio_candidates(p, m)
    else:
        method, candidates = "Cayley", cayley_candidates(p, s)
    inert = solutions(p, n, candidates, -1)
    split = solutions(p, n, split_candidates(p, n), 1)
    return method, inert, split


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("witness", type=Path, nargs="?", default=DEFAULT_WITNESS)
    parser.add_argument("table", type=Path, nargs="?", default=DEFAULT_TABLE)
    args = parser.parse_args()
    witness = read_json(args.witness)
    n, y0, primes = int(witness["N"]), int(witness["y"]), witness["primes"]
    require(len(primes) == len(set(primes)) == 57 and prod(primes) == n,
            "wrong factorization")
    require(all(p > 5 and prime_divisors(p) == [p] for p in primes), "nonprime factor")
    require(0 < y0 < n and pair_passes(n, y0, n), "witness congruence")
    require(all(pow(y0*y0-4, (p-1)//2, p) == p-1 for p in primes),
            "witness character")
    require(set(ORDER) <= set(primes), "wrong selected primes")
    table = read_json(args.table)
    require(tuple(table)[:len(ORDER)] == tuple(map(str, ORDER)), "wrong table order")
    sizes, methods = [], Counter()
    for ix, p in enumerate(ORDER, 1):
        # Enumeration uses only n and p. Read the claimed values after it finishes.
        method, inert, split = solve(p, n)
        values = table[str(p)]
        require(isinstance(values, list) and all(type(a) is int and 0 <= a < p
                                                for a in values), f"{p}: malformed row")
        require(not split, f"{p}: split solutions {split}")
        require(sorted(inert | split) == values, f"{p}: mismatch {sorted(inert | split)}")
        require(y0 % p in inert and inert == {-a % p for a in inert}, f"{p}: symmetry")
        if p <= 1000:
            brute = {a for a in range(p) if (a*a-4) % p and pair_passes(p, a, n)}
            require(brute == inert | split, f"{p}: brute force discrepancy")
        sizes.append(len(inert))
        methods[method] += 1
        print(f"{ix:2}  p={p:9}  {method:6}  inert={len(inert):2}  split={len(split)}  OK",
              flush=True)
    print("Methods:", dict(methods))
    print("Distribution:", dict(sorted(Counter(sizes).items())))
    print("Rows:", len(ORDER), "Total residues:", sum(sizes))
    print("Selected modulus:", prod(ORDER))
    print("Local CRT choices:", prod(sizes))


if __name__ == "__main__":
    main()
