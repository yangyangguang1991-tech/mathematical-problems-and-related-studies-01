"""Exact residue counts, plus direct evaluation of the decimal blocks."""
from fractions import Fraction as Q
from collections import Counter
from math import factorial

if not __debug__:
    raise RuntimeError("Run without optimization.")


def order(n, p):
    assert n > 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def block(n, k):
    if n % 10 == 0:
        # Retain the original exponent.
        return pow(n // (10 ** min(order(n, 2), order(n, 5))), n, 10**k)
    return pow(n, n, 10**k)


def histogram(p, j, h):
    size = p**j
    # The zero residue has valuation at least j, recorded as j.
    val = [j] + [order(t, p) for t in range(1, size)]
    return Counter((a, val[(i+h) % size]) for i, a in enumerate(val))


def sign(a, b):
    return (a > b) - (a < b)


def bounds(h, j):
    # Count independently modulo each prime power before taking the product.
    low = ambiguous = 0
    a2, a5 = histogram(2, j, h), histogram(5, j, h)
    for (a, b), u in a2.items():
        for (c, d), v in a5.items():
            if a == c == j or b == d == j:
                ambiguous += u*v
            elif sign(a, c) != sign(b, d):
                low += u*v
    return Q(low, 10**j), Q(low + ambiguous, 10**j)


def density(h):
    m = min(order(h, 2), order(h, 5))
    r = h // (10**m)
    return Q(14 if r % 2 == 0 else 44 if r % 5 == 0 else 41, 45 * 10**m)


def main():
    checks = 0
    for k in range(1, 9):
        for r in range(1, 2001):
            n = r * 10**max(2, k)
            x = block(n, k)
            a, b = order(r, 2), order(r, 5)
            assert (x % 2**k, x % 5**k) == (int(a <= b), int(a >= b))
            if k == 2:
                assert x // 10 == {1: 7, 0: 0, -1: 2}[sign(a, b)]
    for h in list(range(1, 101)) + [125, 128, 625, 700, 1000, 5000, 10000]:
        low, high = bounds(h, 6)
        assert low <= density(h) <= high
        assert high - low <= Q(2, 10**6)
        checks += 1
    for j in range(5, 40):
        assert block(10**j + 400*25, 2) == 1
    for period in range(1, 101):
        c = 100*factorial(period+1)
        x = 10**len(str(c))
        assert c % period == 0 and block(x+c, 2) == 76 and block(x, 2) == 1
    print("PASS: 16000 blocks,", checks, "density brackets, 35 witnesses, 100 shifts.")


if __name__ == "__main__":
    main()
