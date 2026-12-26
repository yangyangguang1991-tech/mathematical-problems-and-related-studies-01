"""Finite tests of greedy blocks, simultaneous roots and the upper-sieve change of variables."""
from itertools import combinations
from math import isqrt

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

P = [n for n in range(2, 5001) if prime(n)]

def greedy(start, intervals, r):
    decisions = {}
    results = []
    for X in intervals:
        default = tuple(range(1, r + 1))
        def passes(p):
            return p >= start and all(p % g not in choices for g, choices in decisions.items() if g < p)
        for p in P:
            if p > X:
                break
            if p not in decisions and passes(p):
                decisions[p] = default
        base = [p for p in P if X < p <= 2 * X and passes(p)]
        for i in range(0, len(base), r + 1):
            p = base[i]
            choices = [q-p for q in base[i+1:i+1+r]]
            for t in default:
                if len(choices) < r and t not in choices:
                    choices.append(t)
            assert len(set(choices)) == r and 0 < min(choices) <= max(choices) < p
            decisions[p] = choices
        # Replay, marking arithmetic progressions independently of candidate groups.
        excluded = set()
        replay = []
        for p in P:
            if p > 2 * X:
                break
            if p < start or p in excluded:
                continue
            replay.append(p)
            for t in decisions[p]:
                excluded.update(range(p + t, 2 * X + 1, p))
        assert replay == list(decisions)
        actual = [p for p in replay if p > X]
        assert actual == base[::r+1]
        assert len(actual) == (len(base) + r) // (r + 1)
        results.append((X, len(base), len(actual)))
    return results

def local():
    shifts = (-3, -1, 1, 2)
    h = (0, 12, 24)
    seen = [0, 0]
    for q in (31, 37, 41, 43):
        for banned in combinations(shifts, 2):
            for a in h:
                for t in shifts:
                    for ell in (1, 2, 13, 20):
                        # n = ell * p - a + t. Enumerate p mod q, including the root p = 0.
                        bad = set()
                        for p in range(q):
                            n = ell*p - a + t
                            if not p or any((n+b-u) % q == 0 for b in h for u in (0,) + banned):
                                bad.add(p)
                        overlap = int(t in banned)
                        assert len(bad) == 1 + len(h)*(1+len(banned)) - overlap
                        seen[overlap] += 1
    return seen

def variable():
    decisions = {}
    for p in P:
        if p >= 7 and all(p % g not in banned for g, banned in decisions.items()):
            shifts = (-1, 1) if len(decisions) % 2 else (1, 2)
            decisions[p] = {t % p for t in shifts}
    runs = [(a,b) for a,b in zip(P,P[1:]) if a in decisions and b in decisions]
    for p in P:
        if p >= 7 and all(p % g not in banned for g, banned in decisions.items()):
            assert p in decisions
    return len(decisions), len(runs), runs[:3]

if __name__ == "__main__":
    for r, first in enumerate((3, 5, 7, 7), 1):
        print(r, greedy(first, (20, 53, 190, 801, 2400), r))
    print("root counts checked without and with an overlap", local())
    print("varying shifts, count and consecutive pairs", variable())
