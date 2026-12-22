"""Independent Taylor coefficient checks for the named constants and the odd/even identities."""
from fractions import Fraction as Q
from math import lcm
from itertools import combinations
import json

from check_roots import echelon


def exponents(d, bound):
    t = 1
    while t <= bound:
        yield t
        t *= d


def series(d, bound):
    f, g, h = ([0]*(bound+1) for _ in range(3))
    g[0] = 1
    for t in exponents(d, bound):
        f[t] += 1
        for n in range(bound, t-1, -1):
            g[n] -= g[n-t]
        for n in range(t, bound+1, t):
            h[n] += 1
    return f, g, h


def main():
    N = 256
    f, g, h = series(2, N)
    f4 = series(4, N)[0]
    alternating, fermat, paper, cantor = ([0]*(N+1) for _ in range(4))
    cantor[0] = 1
    for k, t in enumerate(exponents(2, N)):
        alternating[t] = (-1)**k
        for j in range(1, N//t+1):
            fermat[t*j] += (-1)**(j-1)
        for j in range(t, N+1, 4*t):
            paper[j] += 1
    for t in exponents(3, N//2):
        for n in range(N, 2*t-1, -1):
            cantor[n] += cantor[n-2*t]
    for n in range(N+1):
        assert alternating[n] == 2*f4[n]-f[n]
        assert fermat[n] == 2*(n>0)-h[n]
        parity = n.bit_count() % 2
        assert 1-2*parity == g[n]
        if n:
            odd_part = n // (n & -n)
            assert paper[n] == (odd_part % 4 == 1)
        t = n
        while t and t % 3 != 1:
            t //= 3
        assert cantor[n] == (t == 0)
    for d in range(2, 24):
        lambert = series(d, N)[2]
        previous = 0
        for n in range(1, N+1):
            value, digit_sum = n, 0
            while value:
                value, digit = divmod(value, d)
                digit_sum += digit
            assert digit_sum-previous == d-(d-1)*lambert[n]
            previous = digit_sum
            if d % 2:
                assert (1+(-1)**n)*lambert[n] == (2*lambert[n//2] if n%2==0 else 0)
            else:
                assert (1-(-1)**n)*lambert[n] == (2 if n%2 else 0)
    for b in range(2, 21):
        mat = [[1,0,0,0],[-1,2,0,0],[0,0,-Q(1,2*b),0],[0,0,0,-1]]
        assert len(echelon(mat)) == 4 and -Q(1,2*b)*2*(-1) == Q(1,b)
    masks = 0
    for length in range(1, 10):
        for es in combinations(range(1,10), length):
            L = lcm(*es)
            rows = [[int((i % L) % j == 0) for j in es] for i in es]
            assert all(rows[k][k] == 1 and not any(rows[k][k+1:]) for k in range(length))
            masks += 1
    return dict(series_degree=N, dilations_checked=22, distinct_exponent_subsets=masks,
                affine_transform_bases=19, affine_determinant="1/b",
                checks=["alternating Fredholm", "signed product / digit parity",
                        "reciprocal Fermat sum", "regular paperfolding digits", "ternary Cantor digits",
                        "log-ratio counterexample identities", "digit-sum generating functions",
                        "single-point independence minors"])


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=2))
