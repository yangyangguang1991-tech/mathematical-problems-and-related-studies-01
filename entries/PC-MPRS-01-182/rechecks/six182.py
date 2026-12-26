"""Exact coefficient checks for six sequences and the two pole arguments."""
from fractions import Fraction as Q
from math import gcd


def echelon(columns):
    pivots = {}
    for col in columns:
        v = list(map(Q, col))
        for j in sorted(pivots):
            if v[j]:
                v = [x - v[j] * y for x, y in zip(v, pivots[j])]
        if any(v):
            j = next(i for i, x in enumerate(v) if x)
            pivots[j] = [x / v[j] for x in v]
    return len(pivots)


def quotient(M):
    ms = [m for m in range(1, M + 1) if M % m == 0]
    rows = range(1, 4 * M + 1)
    c = [[int((n - j) % (2 * M) == 0) - int(n == 2 * j) for n in rows]
         for j in range(1, 2 * M + 1)]
    h = [[int(n % m == 0) for n in rows] for m in ms]
    p = [[int(n % (4 * m) == m) for n in rows] for m in ms]
    assert echelon(c + h + p) == len(c) + 2 * len(ms)
    return 2 * len(ms)


def roots(m, r):
    return {Q(j, m) + Q(r, m) for j in range(m)}


def supports():
    two = {}
    three = {}
    for m in range(1, 101):
        if m % 2:
            a = Q(1, 4 * m)
            b = a + Q(1, 2)
            assert a.denominator == b.denominator == 4 * m
            assert (a * m - b * m) % 1 == Q(1, 2)
            assert not any(a in r or b in r for r in two.values())
            two[m] = roots(4 * m, 0)
            assert a in two[m] and b in two[m]
        if m % 3:
            r = roots(2 * m, Q(1, 2))
            a = Q(1, 4 * m)
            assert a in r and not any(a in old for old in three.values())
            assert all(gcd(3, x.denominator) == 1 for x in r)
            three[m] = r
    return len(two), len(three)


def digits(n):
    s = 0
    while n:
        n, a = divmod(n, 3)
        s |= (a == 1)
    return 1 - int(s)


def check(n):
    # Normalized germs: f, alternating f, signed product, h,
    # regular paperfolding, unshifted Cantor.
    v = (n & -n).bit_length() - 1
    u = n >> v
    return (int(u == 1), (-1) ** v * (u == 1), (-1) ** n.bit_count(),
            v + 1, int(u % 4 == 1), digits(n))


def verify(N):
    for n in range(1, N + 1):
        f, j, g, h, p, c = check(n)
        if n % 2 == 0:
            a, b, t, d, e, _ = check(n // 2)
            assert (f, j, g, h, p) == (a, -b, t, d + 1, e)
        else:
            assert (f, j, g, h, p) == (n == 1, n == 1,
                                         -check(n // 2)[2] if n > 1 else -1,
                                         1, n % 4 == 1)
        assert c == int(n % 3 != 1) * (check(n // 3)[5] if n >= 3 else 1)


if __name__ == "__main__":
    verify(10000)
    print("coefficient vectors", 10000)
    print("root supports", *supports())
    for m in (1, 3, 5, 9, 15, 21, 35, 45, 63, 105):
        print("period, quotient rank", 4 * m, quotient(m))
