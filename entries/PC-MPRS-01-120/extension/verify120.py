"""Exact examples and enumeration for the recurrence note in entry 120.

Run with Python 3.12 and python-flint 0.8.0. Leave assertions enabled.
"""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Run with Python assertions enabled.")


# The pair (a,b) represents a + b sqrt(3).
def add(*terms):
    return tuple(sum(part) for part in zip(*terms))


def scale(c, u):
    return (c * u[0], c * u[1])


def multiply(u, v):
    a, b = u
    c, d = v
    return (a*c + 3*b*d, a*d + b*c)


def sign(u):
    a, b = u
    if a*b >= 0:
        return (a+b > 0) - (a+b < 0)
    return (1 if a > 0 else -1) * (1 if a*a > 3*b*b else -1)


@lru_cache(None)
def power(n):
    if n == 0:
        return (1, 0)
    if n < 0:
        a, b = power(-n)
        return a, -b
    return multiply((-2, -1), power(n-1))


def examples():
    x = power(1)
    assert multiply(x, power(-1)) == (1, 0)
    u = (Fraction(-3, 2), Fraction(-1, 2))
    assert multiply(u, add(x, (-1, 0))) == scale(-3, x)

    def a(n):
        return multiply(power(n), add(u, (n, 0)))

    d1 = add(a(1), scale(-1, a(0)))
    d2 = add(a(2), scale(-2, a(1)), a(0))
    assert d2 == scale(-1, multiply(x, add(x, (-1, 0))))
    assert sign(d2) != 0

    def quadratic(n):
        return add(a(0), scale(n, d1), scale(n*(n-1)//2, d2))

    def cubic(n):
        return 1-3*n*n, -Fraction(n**3+n, 2)

    indices = range(-256, 257)
    first = [n for n in indices if cubic(n) == power(n)]
    second = [n for n in indices if quadratic(n) == a(n)]
    assert first == [-3, -1, 0, 1, 3]
    assert second == [0, 1, 2, 3]
    print("Zeros in [-256,256] for 4+1 and 3+2", first, second)


def determinant(matrix):
    # For each column mask, append the next row and account for inversions.
    partial = {0: (1, 0)}
    for row in matrix:
        following = {}
        for used, value in partial.items():
            for j, element in enumerate(row):
                if used & (1 << j):
                    continue
                new = used | (1 << j)
                weight = -1 if (used >> j).bit_count() % 2 else 1
                term = scale(weight, multiply(value, element))
                following[new] = add(following.get(new, (0, 0)), term)
        partial = following
    return partial[(1 << len(matrix))-1]


def sign_samples():
    count = 0
    for m in range(1, 5):
        for parities in product((0, 1), repeat=2*m):
            for orientation in (1, -1):
                nodes = [24*i+a for i, a in enumerate(parities, 1)]
                rows = [[(n**j, 0) for j in range(m+1)]
                        + [scale(n**j, power(orientation*n)) for j in range(m)]
                        for n in nodes]
                left = determinant([row[:m] + row[m+1:] for row in rows])
                right = determinant([row[:-1] for row in rows])
                pivot = m if orientation > 0 else m-1
                assert (-1)**m * sign(left) * sign(right) == (
                    orientation * (-1)**(m+parities[pivot]))
                count += 1
    assert count == 680
    print("Signed cofactor samples for m = 1 through 4", count)


def rational_tests():
    """Check the sharp examples and the rational 3+2 exclusion in Section 8."""
    from math import comb, gcd, isqrt

    for n in (0, 1, 2, 3, 5):
        assert sum((-5)**i * comb(n, i) for i in range(4)) == (-4)**n
    for n in (0, 1, 2, 4, 6):
        assert -300*n*n + 440*n - 32 == (-4)**n * (5*n - 32)
    assert sum(Fraction(comb(13, 3-j)*comb(9+j, j), 2**(10+j))
               for j in range(4)) == Fraction(3529, 4096)
    assert 180*49**4 < 2**30

    def independent_rows(a, b, c, d, w, v):
        # Eliminate the quadratic at 0, a, b. Clear the Vandermonde
        # and scale each of the two exponential columns by v**d.
        den = a*b*(b-a)
        y0 = v**d
        ya = (-w)**a * v**(d-a)
        yb = (-w)**b * v**(d-b)

        def residual(t):
            f = den * (-w)**t * v**(d-t)
            r0 = (b-a)*(t-a)*(t-b)*y0
            ra = -b*t*(t-b)*ya
            rb = a*t*(t-a)*yb
            return f-r0-ra-rb, t*f-a*ra-b*rb

        x1, y1 = residual(c)
        x2, y2 = residual(d)
        return x1*y2 != y1*x2

    count = 0
    for last in range(1, 35):
        for end in range(1, 67):
            y = last*end*(end+last)
            for w in range(2, isqrt(99*y)+1):
                stride = w*w // gcd(w*w, y)
                for a in range(stride, 100, stride):
                    for z in range(2, 32):
                        if a*y % w**z:
                            break
                        width = z+last
                        if not 49 <= a+width+end <= 255:
                            continue
                        if a > width+34 or end > z+35:
                            continue
                        for h in range(max(1, width-35), z):
                            gap = width-h
                            s = end*a*h*(a+h)
                            for v in range(1, w):
                                power_v = v**gap
                                if power_v > s:
                                    break
                                if s % power_v or gcd(w, v) != 1:
                                    continue
                                count += 1
                                assert independent_rows(a, a+h, a+z, a+width, w, v)
    assert count == 983157
    print("Rational 3+2 candidates and nonzero determinants", count)


def main():
    rational_tests()
    examples()
    sign_samples()
    here = Path(__file__).resolve().parent
    expansion = run_path(str(here / "Minors-120.py"))["run"]
    interpolation = run_path(str(here / "Interpolation-120.py"))["test"]
    for d, expected in enumerate(((1712304, 5323, 5323, 11),
                                  (1712304, 132030, 98504, 27)), 1):
        large = expansion(48, d)
        small = interpolation(48, d)
        assert large == expected
        assert small == (large[0], large[2], large[3])
        print("d", d, "sets, first two, all minors, distinct residuals", large)
        print("d", d, "sets, interpolation residuals, distinct residuals", small)


if __name__ == "__main__":
    main()
