"""Prove the additional bound P < m^2/900 under the triangle bounds, G nonzero, P | G.

Run with standard Python 3.10 or later. Only rules.json is read.
Optional argument: the path to rules.json.
"""
import json
import sys
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path

assert __debug__
if not __debug__:
    raise RuntimeError("Assertions must be enabled")

K = 900
LEVELS = (12, 24, 72, 144, 720, 1440, 4320, 12960, 38880)
R = (1, 0, 0, 0)
default_rules = Path(__file__).resolve().with_name("rules.json")
path = Path(sys.argv[1]) if sys.argv[1:] else default_rules
rows = json.loads(path.read_text(encoding="utf-8"))
rules = {}
for i, j, k, fs in rows:
    t = (i, j, k)
    assert t not in rules and all(type(u) is int and 0 <= u < 12 for u in t)
    assert len(fs) in (1, 2)
    if len(fs) == 1:
        assert tuple(fs[0]) != R
        fs = [R, fs[0]]
    for f in fs:
        a, b, c, v = f
        assert all(type(u) is int for u in f)
        assert a >= 0 and a >= c and 2*a + b >= 1
        if tuple(f) != R:
            assert (a*i+b*j+c*k+v) % 12 == 0
    rules[t] = fs
assert len(rules) == 103


def enough(t, d):
    """Coefficientwise compare cg*m^2 with K*u_1(m)*u_2(m), in m-256."""
    r, m, ell = t
    cg, us = 1, []
    for a, b, c, v in rules[(r % 12, m % 12, ell % 12)]:
        cg *= gcd(d, a*r+b*m+c*ell+v)
        slope = 2*a+b
        us.append((slope, 256*slope-a+c+v))
    (a, b), (c, e) = us
    return (cg >= K*a*c and 512*cg >= K*(a*e+b*c)
            and 65536*cg > K*b*e)


def jacobi(a, n):
    """Binary reciprocity for a positive odd denominator."""
    sign = 1
    a %= n
    while a:
        shift = (a & -a).bit_length()-1
        a >>= shift
        if shift % 2 and n % 8 in (3, 5):
            sign = -sign
        if (a & n & 3) == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0


@lru_cache(None)
def divisors(d):
    return [i for i in range(1, d+1) if d % i == 0]


@lru_cache(None)
def cyclo(d):
    return ((1 << d)-1)//prod(cyclo(e) for e in divisors(d)[:-1])


def moduli(d, previous):
    # Only the checked divisibility of 2^e-1 by each modulus is needed.
    result = []
    for e in divisors(d):
        if previous % e == 0:
            continue
        c = cyclo(e)
        for k in range(1, min(2000000//e, 10000)+1):
            u = k*e+1
            if c < u:
                break
            if c % u == 0:
                result.append((u, e))
                while c % u == 0:
                    c //= u
        if c > 1:
            result.append((c, e))
    return sorted(result)


def cut(A, d, previous):
    for u, e in moduli(d, previous):
        if not A:
            break
        assert u > 1 and u % 2 and d % e == 0 and pow(2, e, u) == 1
        if u <= 2000000:
            sq = bytearray(u)
            for i in range(u//2+1):
                sq[i*i % u] = 1
            ar = [pow(2, i, u)-1 for i in range(e)]
            mm = [i*i % u for i in ar]
            ll = [4*(i+1) % u for i in ar]
            A = [t for t in A if sq[(mm[t[1] % e]+ar[t[0] % e]*ll[t[2] % e]) % u]]
        else:
            A = [(r, m, ell) for r, m, ell in A
                 if jacobi(((1 << (m % e))-1)**2
                           + (((1 << (r % e))-1) << ((ell % e)+2)), u) >= 0]
    return A


def lift():
    A, previous = list(rules), 1
    for d in LEVELS:
        assert d % previous == 0 and gcd(d, 30**20) == d
        if d > 12:
            A = [(r+i, m+j, ell+k) for r, m, ell in A
                 for i, j, k in product(range(0, d, previous), repeat=3)]
        count = len(A)
        A = cut(A, d, previous)
        before = len(A)
        A = [t for t in A if not enough(t, d)]
        print(d, count, before, len(A), flush=True)
        if not A:
            break
        previous = d
    assert not A


if __name__ == "__main__":
    lift()
