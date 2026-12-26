"""Compare all determinantal divisors with the two-interval formula."""
from fractions import Fraction
from itertools import combinations
from math import factorial, gcd, lcm

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def supported(x, d):
    y = x
    while (g := gcd(y, d)) > 1:
        y //= g
    return x // y


def prediction(a, d, n, k):
    g = gcd(a, d)
    a //= g
    d //= g
    u = lcm(*range(k, 2*n-k+1))
    v = lcm(*(a+d*j for j in range(k-1, 2*n-k)))
    return Fraction((d**(k-1) * supported(factorial(k-1), d))**2,
                    g * lcm(u // supported(u, d), v))


def determinant(m):
    # Fraction-free elimination. Every leading minor here is nonzero.
    previous = 1
    for h in range(len(m)-1):
        pivot = m[h][h]
        assert pivot
        for i in range(h+1, len(m)):
            for j in range(h+1, len(m)):
                x = m[i][j]*pivot - m[i][h]*m[h][j]
                m[i][j], remainder = divmod(x, previous)
                assert not remainder
        previous = pivot
    return m[-1][-1]


def verify(a, d, n):
    scale = lcm(*(a + d*j for j in range(2*n-1)))
    m = [[scale // (a+d*(i+j)) for j in range(n)] for i in range(n)]
    prev, count = 1, 0
    for k in range(1, n+1):
        subsets = list(combinations(range(n), k))
        divisor = 0
        for rows in subsets:
            for cols in subsets:
                value = determinant([[m[i][j] for j in cols] for i in rows])
                divisor = gcd(divisor, value)
                count += 1
        assert Fraction(divisor, prev * scale) == prediction(a, d, n, k)
        prev = divisor
    return count


if __name__ == "__main__":
    count = sum(verify(a, d, n) for a in range(1, 11)
                for d in range(1, 11) for n in range(1, 7))
    print(f"PASS: {count} minors of 600 matrices, including noncoprime parameters.")
