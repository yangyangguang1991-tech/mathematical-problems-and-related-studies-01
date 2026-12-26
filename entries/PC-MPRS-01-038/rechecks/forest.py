"""Compare exact vertex-cover costs, cyclicity and traversal thresholds."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod


def primes(n):
    sieve = bytearray(n+1)
    for p in range(2, n+1):
        if sieve[p]:
            continue
        yield p
        for j in range(p*p, n+1, p):
            sieve[j] = 1


def subsets(values):
    for r in range(len(values)+1):
        yield from combinations(values, r)


def forest(pool, y, verify=False):
    """Exponentiate costs for exact comparisons. An isolated vertex costs one."""
    P = pool[-1]
    assert y*y > P
    candidates = [p for p in pool if p > y]
    kids = {p: [] for p in candidates}
    parent = {}
    for p in candidates:
        for q in candidates:
            if q*2 >= p:
                break
            if (p-1) % q == 0:
                assert p not in parent
                parent[p] = q
                kids[q].append(p)
    included = {}
    omitted = {}
    for p in reversed(candidates):
        included[p] = Fraction(P, p)*prod(min(included[q], omitted[q]) for q in kids[p])
        omitted[p] = prod(included[q] for q in kids[p])
    best = prod(min(included[p], omitted[p]) for p in candidates if p not in parent)
    all_children = prod(Fraction(P, p) for p in parent)
    assert 1 <= best <= all_children
    if verify:
        incident = sorted(set(parent) | set(parent.values()))
        assert len(incident) <= 19
        brute = min(prod(Fraction(P, p) for p in cover)
                    for cover in subsets(incident)
                    if all(p in cover or q in cover for p, q in parent.items()))
        assert brute == best
    return best, len(parent), sum(p in parent for p in parent.values())


def test_forest():
    table = list(primes(4000))
    cases = chains = nonempty = 0
    for m in range(1, 11):
        for a in range(m):
            if gcd(a, m) != 1:
                continue
            row = [p for p in table if p % m == a]
            for size in (8, 13, 19, 25, 32):
                pool = row[:size]
                for extra in (1, 4, 7):
                    y = isqrt(pool[-1])+extra
                    cost, edges, nested = forest(pool, y, True)
                    cases += 1
                    chains += nested
                    nonempty += int(edges > 0)
    comparisons = 0
    for R in (2, 3, 4, 5):
        P = table[R-1]
        bound, _, _ = forest(table[:R], isqrt(P)+1)
        for selected in combinations(table[:21], R):
            n = prod(selected)
            if gcd(n, prod(p-1 for p in selected)) == 1:
                assert n >= prod(table[:R])*bound
                comparisons += 1
    for R in (50, 125, 300, 500):
        P = table[R-1]
        _, edges, nested = forest(table[:R], isqrt(P)+1)
        chains += nested
    assert chains and nonempty
    print("Forest optima, nonempty graphs and nested edges", cases, nonempty, chains)
    print("Cyclic product lower bounds", comparisons)


def terminal(n, R, ps):
    parts = []
    left = n
    for p in ps:
        if p*p > left:
            break
        if left % p == 0:
            parts.append(p)
            left //= p
            if left % p == 0:
                return False
    if left > 1:
        parts.append(left)
    return len(parts) == R and all((n-1) % (p-1) == 0 for p in parts)


def trees(R, B):
    ps = list(primes(isqrt(B)+1))
    cap = B//prod(ps[1:R])
    pp = list(primes(max(cap, isqrt(B)+1)))[1:]
    nodes = []
    for alg in "NPW":
        levels = Counter()
        threshold = []
        hits = []
        def visit(seq, d, lam):
            Q = seq[-1] if seq else 2
            j = len(seq)
            levels[j] += 1
            if alg == "N" and j == R:
                if (d-1) % lam == 0:
                    hits.append(d)
                return
            if ((alg == "P" and R-j == 1) or
                    (alg == "W" and (R-j <= 2 or d*lam > B))):
                if d*lam > B:
                    threshold.append(j)
                    assert 2*j > R
                v = Q+1 + (pow(d, -1, lam)-Q-1) % lam
                while v*d <= B:
                    levels["terms"] += 1
                    if terminal(v*d, R, ps):
                        hits.append(v*d)
                        if alg == "W":
                            print("W hit at prefix and cofactor", d, v)
                        break
                    v += lam
                return
            for q in pp:
                if q <= Q:
                    continue
                if d*q**(R-j) > B:
                    break
                if gcd(q-1, d) == 1:
                    visit(seq+(q,), d*q, lcm(q-1, lam))
        visit((), 1, 1)
        assert set(hits) == {B}, (alg, R, hits[:20])
        if alg in "NP":
            assert len(hits) == 1
        else:
            assert len(hits) == {3: 1, 4: 3, 5: 4}[R]
            print("W reports before deduplication", len(hits))
        nodes.append(levels.total())
    print("Length and counts for N, P and W", R, *nodes)


def balanced():
    # The sum of the squares of the counts by size counts ordered pairs.
    total = 0
    for K in range(1, 10):
        for target in range(1, 20):
            count = Counter(len(t) for t in subsets(range(1, K+1)) if sum(t) <= target)
            assert sum(v*v for v in count.values())*(K+1) >= count.total()**2
            assert all(j*(j+1) <= 2*target for j in count)
            total += 1
    print("Balanced replacement cases", total)


if __name__ == "__main__":
    test_forest()
    balanced()
    for length, minimum in [(3, 561), (4, 41041), (5, 825265)]:
        trees(length, minimum)
