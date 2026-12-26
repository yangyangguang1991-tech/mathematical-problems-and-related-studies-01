"""Exact tests for the conditional law and the subset selection lemmas."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, prod


def parameters():
    assert (1 + F(1, 1000)) ** 2 > 1 + F(1, 1000)
    for delta in (F(1, 1000), F(1, 50), F(1, 4), F(49, 100), F(4999, 10000)):
        c = F(5, 192) * (1 - 2 * delta) / (1 + delta)
        assert c > 0 and c > F(5, 192) - delta
        for j in range(7, 11):
            e = F(1, 10**j)
            B, alpha, beta = F(5, 12)-e, F(1, 8)-e, F(1, 8)-2*e
            theta = beta / (1 + delta) - e
            rho = theta / 2 - e
            tau = theta + rho - e
            assert 0 < 2*rho < theta and (1+delta)*theta < beta < alpha < F(1, 8)
            assert beta < tau < theta + rho and 2*rho + tau < 3*theta
            assert 0 < c - B*(tau-beta) < 10*e
    print("Strict margins approaching the even-length exponent:", 20)


def overlap():
    Q = (7, 11, 13, 17, 19, 23, 29)
    cases = atom = 0
    for w in range(1, len(Q)):
        D = [prod(U) for U in combinations(Q, w)]
        for j in range(5):
            I = Q[:j]
            cell = Counter(tuple(q for q in I if d % q) for d in D)
            for k in range(j + 1):
                for A in combinations(I, k):
                    t = w - j + k
                    assert cell[A] == (comb(len(Q)-j, t) if t >= 0 else 0)
                    cases += 1
            assert sum(cell.values()) == len(D)
        # One coordinate gives a forced atom, irrespective of the multiplier.
        for q in Q:
            for k in range(1, q):
                assert sum((1+k*d) % q == 1 for d in D) == comb(len(Q)-1, w-1)
                atom += 1
    print("Patterns and identity atoms:", cases, atom)


def squares():
    # Compare exact marginal and joint probabilities at each coordinate.
    tests = 0
    for q in range(5, 150):
        if any(q % p == 0 for p in range(2, isqrt(q)+1)):
            continue
        sq = {a*a % q for a in range(1, q)}
        for t in range(1, q):
            first = {k for k in range(1, q) if (1+k) % q in sq}
            second = {k for k in range(1, q) if (1+k*t) % q in sq}
            assert len(first) == len(second) == (q - 3)//2
            if t == 1:
                assert first == second
            else:
                assert 4 * len(first & second) <= q - 4 - (1 if t in sq else -1)
            tests += 1
    print("Local correlations including coincidences:", tests)


def subset_products():
    # Additive cyclic groups with squarefree exponent. Test the exact
    # support of each subset size and both ends of the length interval.
    tests = 0
    for mod in (3, 5, 6, 10, 15):
        for h in range(1, mod+1):
            if mod % h:
                continue
            for g in range(h):
                if 2*g % h:
                    continue
                pool = list(range(g, mod, h))[:9] * 2
                dp = [Counter() for _ in range(len(pool)+1)]
                dp[0][0] = 1
                for i, v in enumerate(pool):
                    for r in range(i+1, 0, -1):
                        for a, n in dp[r-1].items():
                            dp[r][(a+v) % mod] += n
                for r, c in enumerate(dp):
                    assert sum(c.values()) == comb(len(pool), r)
                    assert all((a-r*g) % h == 0 for a in c)
                    assert c == Counter({(sum(pool)-a) % mod: count
                                         for a, count in dp[len(pool)-r].items()})
                    if r <= 3:
                        assert c == Counter(sum(s) % mod for s in combinations(pool, r))
                    tests += 1
    print("Subset laws by coset and cardinality:", tests)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    parameters()
    overlap()
    squares()
    subset_products()
