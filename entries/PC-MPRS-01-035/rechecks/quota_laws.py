"""Independent small cases for quotas, parity and counting with weights."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import gcd, lcm, prod, isqrt


def factors(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0) + 1
        p += 1
    if n > 1:
        out[n] = 1
    return out


def parity():
    count = Counter()
    for m in range(1, 721):
        for b in range(m):
            B = gcd(m, b)
            f = factors(B)
            lam = lcm(*(p - 1 for p in f))
            phi = prod((p - 1) * p ** (e - 1) for p, e in f.items())
            local = (b - 1) % gcd(m, lam) == 0
            if B % 2 == 0 or B != prod(f) or not local:
                assert gcd(B, 2 * phi) != 1 or not local
                continue
            assert gcd(B, 2 * phi) == 1
            signs = set()
            for s in (-1, 1):
                if (m // B) % 3 == 0 and b % 3 != 1 and (b // B - s) % 3:
                    continue
                if m % 4 == 0 and b % 4 == 3 and (b // B - s) % 4:
                    continue
                signs.add(s)
            conflict = (m % 36 == 0 and b % 12 == 3 and (b // B) % 12 in (5, 7))
            assert conflict == (not signs)
            count[len(signs)] += 1
            if m <= 96 and signs:
                # Check every prefix residue including all possible group products.
                units = [a for a in range(m) if gcd(a, m) == 1]
                ok = [a for a in units if (b - 1) % gcd(a - 1, m) == 0]
                corrections = {u * v % m for u in ok for v in ok}
                assert ok
                for u in units:
                    s3 = (m // B) % 3 == 0 and b % 3 != 1
                    s4 = m % 4 == 0 and b % 4 == 3
                    if s3 and (u - b // B) % 3:
                        continue
                    if s4 and (u - b // B) % 4:
                        continue
                    assert any((B * u * v - b) % m == 0 for v in corrections)
    assert min(count.values()) > 0 and len(count) == 3
    print("Residues with zero, one or two free length parities:", *map(count.get, range(3)))


def assignments():
    # Generate a small family directly with the integer test p-1 | N-1.
    pool = [p for p in range(3, 86, 2) if all(p % q for q in range(2, isqrt(p) + 1))]
    tally = Counter()
    for k in range(3, 6):
        for primes in combinations(pool, k):
            n = prod(primes)
            if not all((n - 1) % (p - 1) == 0 for p in primes):
                continue
            tally["products"] += 1
            for m in range(1, 86):
                B = gcd(n, m)
                L = lcm(*(p - 1 for p in primes if B % p == 0))
                a = [p % m for p in primes if B % p]
                d = lcm(gcd(m, L), *(gcd(m, x - 1) for x in a))
                assert (B * prod(a) - 1) % d == 0 and gcd(B, d) == 1
                for p in primes:
                    L = lcm(L, p - 1)
                assert gcd(m, L) == d
                tally["congruences"] += 1
            for Z in (2, 3, 5):
                h = {p: prod(q**e for q, e in factors(p-1).items() if q > Z)
                     for p in primes}
                for order in permutations(primes):
                    prefix = overlap = 1
                    for p in order:
                        overlap *= gcd(prefix, h[p])
                        prefix = lcm(prefix, h[p])
                    assert prefix * overlap == prod(h.values())
                    tally["orders"] += 1
                for i in range(1, k):
                    for left in combinations(primes, i):
                        t = prod(left)
                        F = n // t
                        lam = lcm(*(p - 1 for p in primes if p not in left))
                        assert gcd(F, lam) == 1 and t % lam == pow(F, -1, lam)
                        tally["splits"] += 1
    assert all(tally[key] > 1 for key in ("products", "orders", "splits", "congruences"))
    print("Carmichael products, quota tests, orders, splits:",
          *(tally[key] for key in ("products", "congruences", "orders", "splits")))


def weighted_sampling():
    # Exact comparison of ordered sampling with the elementary symmetric sum.
    # The common factor p^-1 models the reciprocal prime measure.
    primes = [11, 13, 17, 19, 23, 29, 31]
    w = {p: Fraction(1 + p % 4, p) for p in primes}
    S = sum(w.values())
    tests = 0
    for k in range(1, 6):
        probability = Counter()
        for order in permutations(primes, k):
            pr, rem = Fraction(1), S
            for p in order:
                pr *= w[p] / rem
                rem -= w[p]
            probability[tuple(sorted(order))] += pr
        assert sum(probability.values()) == 1
        dp = [1] + [0] * k
        for p in primes:
            for j in range(k, 0, -1):
                dp[j] += w[p] * dp[j-1]
        assert dp[k] == sum(prod(w[p] for p in c) for c in probability)
        assert len(probability) == len(list(combinations(primes, k)))
        tests += len(probability)
    print("Weighted subset comparisons:", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parity()
    assignments()
    weighted_sampling()
