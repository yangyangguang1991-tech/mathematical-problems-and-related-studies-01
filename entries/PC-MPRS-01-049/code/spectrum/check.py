"""Exact finite checks of the combinatorial claims. No network access."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod, comb


def primes(n):
    return [p for p in range(2, n+1)
            if all(p % d for d in range(2, isqrt(p)+1))]


def factors(n):
    return [p for p in primes(n) if n % p == 0]


def fixed_size():
    modulus = 720
    units = [p for p in primes(modulus+1) if modulus % (p-1) == 0
             and gcd(p, modulus) == 1]
    pairs = [units[:2], units[2:4]]
    pool = units[4:]
    dp = [Counter() for _ in range(len(pool)+1)]
    dp[0][1] = 1
    for p in pool:
        for k in range(len(pool), 0, -1):
            for a, n in dp[k-1].items():
                dp[k][a*p % modulus] += n
    total = hits = 0
    for k, base in enumerate(dp):
        exact = Counter()
        for a, n in base.items():
            for selection in product(*pairs):
                exact[a*prod(selection) % modulus] += n
        direct = Counter(prod(xs+ys) % modulus
                         for xs in combinations(pool, k) for ys in product(*pairs))
        assert direct == exact and direct.total() == 4*comb(len(pool), k)
        total += direct.total()
        hits += direct[1]
    assert hits > 0
    print("PC-MPRS-01-022 fixed-size products modulo 720:", total, "choices,", hits, "hits at 1")


def minimal():
    # The Rth prime is at most cap divided by the first R-1 odd primes' product.
    for R, cap in [(3, 561), (4, 41041), (5, 825265)]:
        bound = cap // prod(primes(20)[1:R])
        ps = primes(bound)[1:]
        found = []
        layers = [0]*(R+1)
        def walk(d, lam, j, i, factors_so_far):
            layers[j] += 1
            if j == R:
                if d % lam == 1:
                    assert all((d-1) % (p-1) == 0 for p in factors_so_far)
                    found.append(d)
                return
            for t in range(i, len(ps)):
                p = ps[t]
                if d*p**(R-j) > cap:
                    break
                new_lam = lcm(lam, p-1)
                if gcd(new_lam, d*p) != 1:
                    continue
                assert d*p*p**(R-j-1) <= cap
                walk(d*p, new_lam, j+1, t+1, factors_so_far+[p])
        walk(1, 1, 0, 0, [])
        assert found == [cap]
        print("PC-MPRS-01-015/PC-MPRS-01-018 A006931 length", R, "minimum", cap, "nodes by depth", layers)
    d, p = 15, 23
    assert p in primes(23) and d*p % 4 == 1 and (d*p-1) % (p-1)
    print("PC-MPRS-01-018 prime-only terminal check fails at 345")


def local(m, b, r):
    B = gcd(m, b)
    fs = factors(B)
    lam = lcm(*(p-1 for p in fs))
    return (B % 2 == 1 and B == prod(fs) and (b-1) % gcd(lam, m) == 0
            and ((m//B) % 3 or b % 3 == 1 or (b//B-(-1)**r) % 3 == 0)
            and (m % 4 or b % 4 != 3 or (b//B-(-1)**r) % 4 == 0))


def quotas():
    tested = density_tests = 0
    for m in range(1, 85):
        units = [a for a in range(1, m+1) if gcd(a, m) == 1]
        masks = {a:gcd(a-1, m) for a in units}
        for B in range(1, m+1):
            if m % B or prod(factors(B)) != B:
                continue
            start = gcd(m, lcm(*(q-1 for q in factors(B))))
            states = {(B % m, start)}
            for r in range(1, 9):
                states = {(v*a % m, lcm(d, masks[a]))
                          for v, d in states for a in units}
                if r < 2:
                    continue
                observed = {v for v, d in states if (v-1) % d == 0}
                expected = {b for b in range(m) if gcd(b, m) == B and local(m, b, r)}
                assert observed == expected, (m, B, r, observed ^ expected)
                tested += 1
        for b in range(m):
            if not (local(m, b, 2) or local(m, b, 3)):
                continue
            allowed = [a for a in units if (b-1) % masks[a] == 0]
            density = Fraction(1)
            for q in factors(m):
                power = q
                while m % power == 0 and (b-1) % power == 0:
                    power *= q
                if m % power == 0:
                    density *= 1 - Fraction(1, power-power//q)
            assert density == Fraction(len(allowed), len(units))
            for r in (len(allowed)+2, len(allowed)+3):
                if not local(m, b, r):
                    continue
                a0 = gcd(b, m)*prod(allowed)*allowed[0]**(r-2-len(allowed))
                assert any((a0*x*y-b) % m == 0 for x in allowed for y in allowed)
                density_tests += 1
    print("PC-MPRS-01-032/PC-MPRS-01-035 quota state comparisons:", tested,
          "density and two-factor corrections:", density_tests)


def signs():
    # (15/p) = -(p/3)(p/5) at p == 3 mod 4.
    units = [a for a in range(120) if gcd(a, 120) == 1]
    eligible = [a for a in units if a % 4 == 3
                and ((a % 3 == 1) != (a % 5 in (1, 4)))]
    assert len(units) == 32 and len(eligible) == 8
    answer = []
    for r in (101, 102):
        for n in range(len(eligible), 0, -1):
            works = False
            for group in combinations(eligible, n):
                d = lcm(*(gcd(a-1, 120) for a in group))
                states = {prod(group) % d}
                for _ in range(r-n):
                    states = {z*a % d for z in states for a in group}
                if 1 in states:
                    works = True
                    break
            if works:
                answer.append(Fraction(n, len(units)))
                break
    assert answer == [Fraction(3, 16), Fraction(1, 4)]
    print("PC-MPRS-01-039 base 15, positive sign, R=101 and R=102:", *answer)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    fixed_size()
    minimal()
    quotas()
    signs()
    print("Finite combinatorial identities verified.")
