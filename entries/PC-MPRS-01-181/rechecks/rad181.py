"""Unit-fiber and polynomial-period tests for squarefree extraction."""
from math import gcd, lcm, prod
from fractions import Fraction as Q


def masked(u, w, primes):
    modulus = prod(primes) ** w
    x = 0
    for p in primes:
        if u % p:
            f = modulus // (p ** w)
            x += u * f * pow(f, -1, p ** w)
    return x % modulus


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(Q, row))
        for j in sorted(pivots):
            if v[j]:
                v = [x - v[j] * y for x, y in zip(v, pivots[j])]
        if any(v):
            j = next(i for i, x in enumerate(v) if x)
            pivots[j] = [x / v[j] for x in v]
    return len(pivots)


def unit_rows(primes, w):
    b, t = prod(primes), primes[-1]
    for second in (False, True):
        if second and b == 6 and w == 2:
            yield True, [1, 19]
            continue
        M = b ** w
        R = M // t if second else M
        L = R // b
        values = []
        for x in range(t):
            if gcd(1 + L*x, b) > 1:
                continue
            for j in range(x, b, t):
                v = next(1 + L*j + a*R for a in range(t)
                         if (L*(j-x) + a*R) % (t**w) == 0)
                assert gcd(v, b) == 1 and v % R == 1 + L*j
                values.append(v)
        yield second, values


def test(primes, w):
    # Verify the target is outside the span of all lower-precision
    # functions by including every indistinguishability class as a column.
    b, t = prod(primes), primes[-1]
    M = b ** w
    for second, pts in unit_rows(primes, w):
        if second and b == 6 and w == 2:
            assert [(t*v) % M - masked(t*v, w, primes)
                    for v in pts] == [-24, 12]
            continue
        R = M // t if second else M
        low = []
        for p in primes:
            period = R // t if p == t else M // p
            for u in sorted({v % period for v in pts}):
                low.append([int(v % period == u) for v in pts])
        testrow = [v % R for v in pts]
        assert rank(low + [testrow]) == rank(low) + 1
        if second:
            assert rank(low + [ [masked(t*v, w, primes) for v in pts] ]) == rank(low)


def period(primes, w):
    b = prod(primes)
    lam = lcm(*[(p - 1) * p ** (w - 1) for p in primes])
    den = 2
    a, rem = 0, lam * den
    while gcd(rem, b) > 1:
        rem //= gcd(rem, b)
        a += 1
    h = 1
    while (b ** h - 1) % rem:
        h += 1
    P = lambda n: n * (n - 1) // 2 + 2
    count = 0
    for u in range(1, 41):
        if u % b == 0:
            continue
        for v in range(a + 1, a + 4):
            n = u * b ** v
            e, f = P(n), P(n * b ** h)
            assert min(e, f) >= w and (e - f) % lam == 0
            assert pow(u, e, b ** w) == pow(u, f, b ** w)
            count += 1
    return count


if __name__ == "__main__":
    bases = [(2, 3), (2, 5), (2, 7), (3, 5), (3, 7),
             (2, 3, 5), (2, 5, 7), (3, 5, 7)]
    for primes in bases:
        for w in (2, 3):
            test(primes, w)
    print("unit tests", len(bases) * 4)
    print("iterated powers", sum(period(primes, w) for primes in bases + [(2,), (3,)]
                                 for w in (1, 2, 3)))
    print("constant exponent check", masked(2, 2, (2, 5)), 2 % 100)
    assert masked(2, 2, (2, 5)) == 52
