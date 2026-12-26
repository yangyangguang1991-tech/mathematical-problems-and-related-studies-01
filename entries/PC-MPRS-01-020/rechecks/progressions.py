"""Independent finite checks for two progressions and fixed divisors."""
from math import gcd, lcm, prod, isqrt
from functools import cache


@cache
def prime_factors(n):
    f = []
    for q in range(2, isqrt(n) + 1):
        if n % q == 0:
            f.append(q)
            while n % q == 0:
                n //= q
    return tuple(f + ([n] if n > 1 else []))


def valuation(q, n, cap):
    t = 0
    while t < cap and n % q == 0:
        t += 1
        n //= q
    return t


def local(m, b, d, a, r, fixed):
    for q in prime_factors(m):
        e = valuation(q, m, m)
        h = valuation(q, d, e)
        f = int(fixed % q == 0)
        j = valuation(q, b-1, e)
        if e == f or e == j or (a-1) % (q**h):
            continue
        assert j >= h and e-f >= j+1
        size = q**(j+1-h) if h else q**j * (q-1)
        assert size > 1
        if size == 2:
            z = 1 + q**h if h else -1
            if (b//fixed - z**r) % (q**(j+1)):
                return False
    return True


def classes():
    count = yes = prefixes = 0
    for m in range(1, 51):
        units = [x for x in range(m) if gcd(x, m) == 1]
        for b in range(m):
            fixed = gcd(b, m)
            fs = prime_factors(fixed)
            if fixed % 2 == 0 or fixed != prod(fs):
                continue
            if any((b-1) % gcd(p-1, m) for p in fs):
                continue
            for d in range(1, m+1):
                if m % d:
                    continue
                for a in range(d):
                    if gcd(a, d) > 1 or any(p % d != a for p in fs):
                        continue
                    free = [x for x in units if x % d == a
                            and (b-1) % gcd(m, x-1) == 0]
                    pair = {x*y % m for x in free for y in free}
                    start = {fixed % m}
                    for r in range(2, 7):
                        if pow(a, r+len(fs), d) == b % d:
                            count += 1
                            passes = local(m, b, d, a, r, fixed)
                            successes = sum(any(v*z % m == b for z in pair)
                                            for v in start)
                            assert passes == bool(successes), (m, b, d, a, r)
                            if passes:
                                assert free and successes == len(start)
                                yes += 1
                                prefixes += successes
                        start = {v*x % m for v in start for x in free}
    print("tests, feasible, prefixes by residue", count, yes, prefixes)


def order(a, m):
    t = 1
    for j in range(1, m+1):
        t = t*a % m
        if t == 1 % m:
            return j
    return 0


def seeds():
    bound = 886281
    limit = bound//(33*59)
    pool = [p for p in range(12, limit+1) if p % 24 == 11
            and prime_factors(p) == (p,)]
    assert pool[:3] == [59, 83, 107] and 3*prod(pool[:3]) > bound
    pairs = [(p, q) for p in pool for q in pool if p < q and 33*p*q <= bound]
    good = []
    for p, q in pairs:
        m, D = 33*p*q, lcm(5, (p-1)//2, (q-1)//2)
        o = order(m, D)
        if o % 2 == 1:
            good.append((p, q, m, D, o))
    assert len(pairs) == 19 and good == [(107, 251, bound, 6625, 325)]
    print("pairs, successful parameters", len(pairs), good)
    for m, D, a, period in [(3, 1, 3, 2), (bound, 6625, 3739, 650)]:
        assert lcm(*(p-1 for p in prime_factors(m))) == 2*D
        assert a % 8 == 3 and gcd(a, 8*D) == 1 and gcd(a-1, 8*D) == 2
        assert (a+pow(m, (period//2-1)//2, D)) % D == 0
        assert (m*a*a-1) % D == (pow(a, period, D)-1) % D == 0
    print("parameter rows verified")


def layers():
    for L in range(1, 700):
        if L != prod(prime_factors(L)):
            continue
        divs = [d for d in range(1, L+1) if L % d == 0]
        groups = [sum(2**len(prime_factors(d)) for d in divs
                      if d.bit_length() == j)
                  for j in range(1, L.bit_length()+1)]
        assert sum(groups) == 3**len(prime_factors(L))
        assert max(groups)*len(groups) >= sum(groups)
        for M in range(2, 10):
            assert all(M*L > d for d in divs)
    print("squarefree layers through 699 verified")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    layers()
    classes()
    seeds()
