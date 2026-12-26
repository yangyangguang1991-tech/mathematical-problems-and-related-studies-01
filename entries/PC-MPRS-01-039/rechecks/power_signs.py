"""Exact order and sign checks. The finite prime search proves no density claim."""
from collections import Counter
from itertools import product, combinations
from math import gcd, isqrt, prod


def primes(bound):
    sieve = bytearray([1]) * (bound + 1)
    for p in range(2, isqrt(bound) + 1):
        if sieve[p]:
            for t in range(p * p, bound + 1, p):
                sieve[t] = 0
    return [p for p in range(2, bound + 1) if sieve[p]]


def odd(n):
    while n % 2 == 0:
        n //= 2
    return n


def relation(bases, s):
    # Bases in this check have no prime factors above 5. A row encodes
    # sign followed by valuations at 2, 3, 5.
    rows = []
    for b in bases:
        row = [int(b < 0)]
        q = abs(b)
        for p in (2, 3, 5):
            v = 0
            while q % p == 0:
                q //= p
                v += 1
            row.append(v)
        assert q == 1
        rows.append(row)
    n = 1 << s
    for t in product(range(n), repeat=len(bases)):
        sign, two, three, five = (sum(e * v for e, v in zip(t, col))
                                   for col in zip(*rows))
        if three % n or five % n:
            continue
        if s == 2:
            # The negative fourth powers of rational multiples of 1+i
            # have valuation 2 mod 4 and change the required sign.
            if two % 4 == 2 * ((1 + sign) % 2):
                return True
        elif sign % 2 and two % (n if s == 1 else n // 2) == 0:
            return True
    return False


def prime_cases():
    P = primes(5000000)
    allowed, excluded, limited = 0, 0, 0
    largest = 0
    for s in range(1, 6):
        pp = [p for p in P if p > 5 and (p-1) // odd(p-1) == 2**s]
        for bases in [(1,), (-1,), (-4,), (-16,), (-81,), (2, -2), (-2, -4),
                      (2, -8), (-9, 5), (6, 10), (2, 3), (3, -15), (-2, -3)]:
            bad = relation(bases, s)
            witness = next((p for p in pp
                            if all(pow(b, odd(p-1), p) == 1 for b in bases)), None)
            if bad:
                assert witness is None, (s, bases, witness)
                excluded += 1
            elif witness is not None:
                allowed += 1
                largest = max(largest, witness)
            else:
                limited += 1
                print("No witness through the cutoff:", s, bases)
    assert [s for s in range(1, 6) if not relation([-4], s)] == [2, 3, 4, 5]
    assert [s for s in range(1, 6) if not relation([-16], s)] == [4, 5]
    assert (allowed, excluded, limited, largest) == (36, 29, 0, 411361)
    print("Largest first witness above 5:", largest)
    print("With witnesses, excluded, no witness within finite bound:", allowed, excluded, limited)


def carmichael_cases():
    P = primes(109)[1:]
    shapes = Counter()
    tests = 0
    for k in range(3, 6):
        for subset in combinations(P, k):
            N = prod(subset)
            if any((N - 1) % (p-1) for p in subset):
                continue
            j = sum(p % 4 == 1 for p in subset)
            if j:
                assert (k - j) % 2 == 0
            shapes[k, j] += 1
            u = odd(N - 1)
            for b in range(-21, 22):
                if not b:
                    continue
                for e in (1, -1):
                    local = all(pow(e*b, odd(p-1), p) == 1 for p in subset)
                    assert (pow(b, u, N) == e % N) == local
                    tests += 1
    assert any(0 < j < k for k, j in shapes)
    print("Counts by length and number of primes one modulo four:", sorted(shapes.items()))
    print("Direct powers and local criteria:", tests)


def support():
    # The full group at modulus 120 is small enough to enumerate each
    # power of every possible support with the signs for the base 15.
    from math import lcm
    classes = [a for a in range(3, 120, 4) if gcd(a, 120) == 1
               and ((a % 3 == 1) != (a % 5 in (1, 4)))]
    assert len(classes) == 8
    best = Counter()
    for size in range(1, 9):
        for T in combinations(classes, size):
            d = lcm(*(gcd(a-1, 120) for a in T))
            states = {prod(T) % d}
            for R in range(size, 43):
                if 1 % d in states:
                    best[R] = max(best[R], size)
                states = {x*a % d for x in states for a in T}
    assert all(best[R] == (6 if R % 2 else 8) for R in range(16, 43))
    print("Optimal base-15 support sizes at lengths 41 and 42:", best[41], best[42])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    prime_cases()
    carmichael_cases()
    support()
