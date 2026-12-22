"""Finite comparisons of exponent classes and sequence identities."""
from collections import Counter
from functools import cache
from math import comb, gcd


@cache
def phi(n):
    return sum(gcd(x, n) == 1 for x in range(1, n+1))


def coeff(n, y, k):
    a, b = 1, 0
    u, v = 1, 1
    while k:
        if k % 2:
            a, b = (a*u+y*b*v) % n, (a*v+b*u) % n
        u, v = (u*u+y*v*v) % n, 2*u*v % n
        k //= 2
    return a, b


def order(n):
    s = 1
    for k in range(1, n):
        s = (2*s) % n
        if s == 1:
            return k
    raise ValueError(n)


def four(n):
    t = (n-1)//2
    return (pow(2, n-1, n), (2*n-1)*pow(2, t, n) % n,
            (4*((3*n+3)//4)-2) % n,
            (pow(2, t+1, n)+(n//4)*pow(2, t+2, n)) % n)


def strong(a, n):
    k = n-1
    while k % 2 == 0:
        k //= 2
    z = pow(a, k, n)
    if z == 1:
        return True
    while k < n-1:
        if z == n-1:
            return True
        z = z*z % n
        k *= 2
    return False


def compare(n):
    t = (n-1)//2
    got = Counter()
    for r in range(1, n):
        y = pow(2, r, n)
        if (n % 8 in (3, 5) and r % 2 and pow(2, n-1, n) == 1
                and pow(y, t, n) == n-1
                and coeff(n, y, n+1) == ((1-y) % n, 0)):
            got[gcd(r-1, n-1)//2] += 1
    if pow(2, t, n) != n-1:
        assert not got
        return 0
    d = order(n)//2
    evens = [comb(n, j) % n for j in range(0, n+1, 2)]
    odds = [comb(n, j) % n for j in range(1, n+1, 2)]
    groups = Counter()
    for j in range(d):
        y = pow(2, 2*j+1, n)
        a, b = 0, 0
        for u, v in zip(reversed(evens), reversed(odds)):
            a, b = (a*y+u) % n, (b*y+v) % n
        if a == 1 and b == n-1:
            groups[gcd(j, d)] += 1
    for h in range(1, t+1):
        g = gcd(h, d)
        expect = groups[g]*(phi(t//h)//phi(d//g)) if t % h == 0 else 0
        assert got[h] == expect, (n, d, h)
    return sum(got.values())


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("exponent classes through 599", sum(compare(n) for n in range(3, 600, 2)))
    assert [order(p) for p in (11, 131, 331)] == [10, 130, 30]
    n = 476971
    assert 11*131*331 == n and (n-1) % 330
    assert (n-131)//130 == 3668 and gcd(3668, 132) == 4
    assert [coeff(331, pow(2, r, 331), n)[0] for r in (65, 195, 325)] == [53, 1, 91]
    assert [r for r in range(1, 390, 2) if coeff(n, pow(2, r, n), n) == (1, n-1)] == [195]
    print("admissible exponent modulo 390", 195)
    exponents = Counter()
    examples = [476971, 5455590801, 186082586691, 719565156651]
    for n in [*range(3, 50000, 2), *examples]:
        t = (n-1)//2
        z = pow(2, t, n)
        member = four(n) == (1, 1, 1, 1)
        assert member == (z == n-1 and n % 8 == 3)
        if n % 8 in (3, 5):
            assert (z == n-1) == strong(2, n)
        if z == n-1:
            assert n % 8 in (3, 5) and strong(4, n)
        if n % 3 == 0 and n > 3:
            assert member == (n % 8 == 3 and strong(2, n))
        if member:
            m = t
            j = int(n % 3 != 0)
            while m % 3 == 0:
                m //= 3
                j += 1
            exponents[j] += 1
            mod = n * 3**j
            assert pow(2, t, mod) == mod-1 and pow(2, t, 3*mod) != 3*mod-1
    print("maximum extra exponents, odd inputs below 50000 and four examples", sorted(exponents.items()))
    for n in examples[1:]:
        print(n, four(n), (pow(2, (n-1)//2, 3*n)+1) % (3*n))


if __name__ == "__main__":
    main()
