"""Exact checks of progression classes, completions, and cyclic products."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, factorial, gcd, isqrt, lcm, prod


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def subsets(seq):
    for k in range(len(seq)+1):
        yield from combinations(seq, k)


def factors(n):
    q = 2
    while q*q <= n:
        while n % q == 0:
            yield q
            n //= q
        q += 1
    if n > 1:
        yield n


def progressions():
    # Compute the indicator on prime-power data. Average over all characters
    # by orthogonality before expanding the zero-exponent corrections.
    seen = 0
    for m in range(1, 41):
        for a in range(1, m+1):
            if gcd(a, m) > 1:
                continue
            g = gcd(a-1, m)
            M = m//g
            b = (a-1)//g
            assert gcd(b, M) == 1
            primes = sorted(set(factors(g)))
            for v in range(1, 251):
                # A term with a missing required prime cancels. For the other
                # primes a deficient positive valuation makes both local terms zero.
                pos = prod((-1+1 if v % q else int(v % (q**list(factors(g)).count(q)) == 0))
                           for q in primes)
                computed = pos * int(gcd(v//g, M) == 1 and (v//g-b) % M == 0)
                assert bool(computed) == ((v+1-a) % m == 0)
                seen += 1
    print("Progression indicators", seen)


def shifted_sieve():
    seen = 0
    for m in range(1, 24):
        for a in range(1, m+1):
            if gcd(a, m) > 1:
                continue
            for M in (1, 2, 7, 24, 91):
                if gcd(m, M) > 1:
                    continue
                interval = [v for v in range(31, 290) if (1+M*v-a) % m == 0]
                selected = [q for q in (2, 3, 5, 7, 11, 13) if m*M % q]
                exact = sum(gcd(1+M*v, 30030) == 1 for v in interval)
                terms = Counter()
                for part in subsets(selected):
                    d = prod(part)
                    num = sum((1+M*v) % d == 0 for v in interval)
                    assert abs(num*m*d - 259) < m*d
                    terms[len(part)] += num
                partial = 0
                for k in range(len(selected)+1):
                    partial += (-1)**k*terms[k]
                    assert (-1)**k*(partial-exact) >= 0
                assert partial == exact
                seen += 1
    print("Short interval sieve counts", seen)


def powers():
    # Test the margin injection used for the squared divisor function.
    total = 0
    for C in range(1, 9):
        for j in range(30):
            assert comb(C+j-1, j)**2 <= comb(C*C+j-1, j)
            total += 1
    # Smoothed summation weights after k forward differences equal one on
    # the left, lie between zero and one on the transition, then vanish.
    kernels = 0
    for k in range(1, 8):
        for step in (1, 2, 4, 7):
            for n in range(1, 110):
                w = sum((-1)**(k-i)*comb(k, i)*max(0, 31+i*step-n)**k
                        for i in range(k+1))
                f = Fraction(w, factorial(k)*step**k)
                assert 0 <= f <= 1
                assert n > 31 or f == 1
                assert n < 31+k*step or f == 0
                kernels += 1
    print("Prime power inequalities and difference kernels", total, kernels)


def compatible():
    # Samples need not be large enough for equidistribution. Test all
    # coefficients for a finite progression including complementary sizes.
    checks = 0
    for m, a in ((1, 0), (3, 1), (4, 3), (6, 5), (8, 5), (9, 4)):
        primes = [p for p in range(1001, 4000) if prime(p) and p % m == a]
        pool = primes[:9]
        pairs = [tuple(primes[-2*i-2:-2*i] if i else primes[-2:]) for i in range(3)]
        H = lcm(*(p-1 for p in pool))
        M = lcm(H, *(p-1 for pair in pairs for p in pair))
        d = gcd(H, m)
        assert d == gcd(a-1, m) == gcd(M, m)
        pool = [p for p in pool if gcd(p, M) == 1]
        assert all(gcd(p, M) == 1 for pair in pairs for p in pair)
        t = prod(pool) % M
        for chosen in subsets(pool):
            v = prod(chosen) % M
            c = prod(p for p in pool if p not in chosen) % M
            assert c == t*pow(v, -1, M) % M
            for picked in product(*pairs):
                out = v*prod(picked) % M
                assert out % d == pow(a, len(chosen)+len(pairs), d)
                checks += 1
    print("Compatible selections including complements", checks)


def minima():
    primes = [p for p in range(2, 2400) if prime(p)]
    checked = 0
    for m in range(1, 12):
        for a in range(m):
            if gcd(a, m) > 1:
                continue
            pool = [p for p in primes if p % m == a][:16]
            for R in (2, 3, 4):
                P = pool[R-1]
                best = []
                for selected in combinations(pool, R):
                    n = prod(selected)
                    is_cyclic = gcd(n, prod(p-1 for p in selected)) == 1
                    assert is_cyclic == all((p-1) % q for p in selected for q in selected)
                    extra = prod(Fraction(P, p) for p in pool[:R] if p not in selected)
                    extra *= prod(Fraction(p, P) for p in selected if p > P)
                    assert extra == Fraction(n, prod(pool[:R]))
                    if is_cyclic:
                        best.append(n)
                    checked += 1
                if best:
                    assert min(best) >= prod(pool[:R])
    print("Cyclic products and exact excess ratios", checked)


if __name__ == "__main__":
    progressions()
    shifted_sieve()
    powers()
    compatible()
    minima()
