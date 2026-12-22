"""Independent finite checks for the two digit reductions and their ranks."""
from fractions import Fraction as Q
from math import gcd


def last(n):
    assert n > 0
    while n % 10 == 0:
        n //= 10
    return n % 10


def w(n):
    if n % 10 == 9:
        return 10 - 2 * ((n + 1) // 10) % 10
    return sum(pow(j, n, 10) for j in range(n, n + 3)) % 10


def check_digits(limit):
    table = [w(n) for n in range(1, 101)]
    for n in range(1, limit + 1):
        s = sum(j ** n for j in range(n, n + 3))
        assert (s % 10 == 0) == (n % 10 == 9)
        value = table[(n - 1) % 100]
        if n % 50 == 49:
            value -= last((n + 1) // 50)
        assert value == last(s)
        if n % 10 == 9:
            q, r = divmod(s, 2 * (n + 1))
            assert r == 0 and q % 10 == 9
    for k in (0, 1, 2, 3, 4, 7):
        diff = [last(j ** (k * j + 1)) - last(j) for j in range(1, 101)]
        for n in range(1, 1001):
            assert last(n ** (k * n + 1)) - last(n) == diff[(n - 1) % 100]


def rank(columns):
    basis = {}
    for col in columns:
        v = list(map(Q, col))
        for j in sorted(basis):
            if v[j]:
                v = [x - v[j] * y for x, y in zip(v, basis[j])]
        if any(v):
            j = next(i for i, x in enumerate(v) if x)
            basis[j] = [x / v[j] for x in v]
    return len(basis)


def periodic_rank(h):
    rows = range(1, 10 * h + 1)
    c = [[int((n - j) % h == 0) - int(n == 10 * j) for n in rows]
         for j in range(1, h + 1)]
    b = [[n // m % 10 if n % m == 0 else 0 for n in rows]
         for m in range(1, h + 1) if h % m == 0]
    expected = sum(h % m == 0 and m % 10 != 0 for m in range(1, h + 1))
    assert rank(c) == h and rank(c + b) == h + expected
    return len(b), expected


def fiber_checks():
    checks = 0
    for m in range(1, 10001):
        if m % 10 == 0:
            continue
        r = next(1 + j * m for j in range(1, 10) if (1 + j * m) % 10 > 1)
        assert (r - 1) % m == 0 and gcd(r, m) == 1
        assert (10 * m) // gcd(r, 10 * m) > m
        checks += 1
    return checks


if __name__ == "__main__":
    check_digits(2500)
    print("three-power sums 2500")
    print("single powers 6000")
    print("pairs of roots", fiber_checks())
    for h in (1, 2, 5, 10, 12, 20, 30, 60):
        print("period, inputs, quotient rank", 10 * h, *periodic_rank(h))
