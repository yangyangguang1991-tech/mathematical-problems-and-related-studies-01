"""Compare the residue, prime-coordinate and increment computations."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod


def main():
    limit = 10
    primes = [2, 3, 5, 7]
    laws = []
    for p in primes:
        k = 1
        while k*p <= limit:
            k *= p
        law = []
        j = 1
        while j < k:
            law.append((j, Q(p-1, p*j)))
            j *= p
        law.append((k, Q(1, k)))
        assert sum(m for v, m in law) == 1
        laws.append(law)
    model = [(prod(v for v, m in row), prod(m for v, m in row))
             for row in product(*laws)]
    period = lcm(*range(1, limit+1))
    count = 0
    for seed in range(16):
        a = [0] + [(d**2 + seed*d + seed) % 11 for d in range(1, limit+1)]
        f = [0] + [max(a[d] for d in range(1, n+1) if n % d == 0) - a[1]
                   for n in range(1, limit+1)]
        def G(n, y):
            return max(f[d] for d in range(1, y+1) if n % d == 0)
        total = Q()
        for b in range(2, limit+1):
            def h(m):
                return max(0, f[b] - G(b*m, b-1))
            P = lcm(*(c//gcd(c, b) for c in range(1, b)))
            H = Q(sum(h(m) for m in range(1, P+1)), P)
            assert H == sum(prob*h(v) for v, prob in model)
            total += H/b
            direct = 0
            for n in range(1, period+1):
                z = G(n, b)
                assert z - G(n, b-1) == (0 if n % b else h(n//b))
                direct += z
                count += 1
            assert total == Q(direct, period)
    print("families", seed+1, "cutoffs per family", limit-1)
    print("prime states", len(model), "period", period)
    print("pointwise comparisons", count)


if __name__ == "__main__":
    main()
