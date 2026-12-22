#!/usr/bin/env python3
"""Exact expected level-zero departures for the centered PT family.

Only Python standard library. No dependence on the general bound implementation.
Usage: python centered.py --a 3 --c -9 --depth 4
       python centered.py --self-test
"""
import sys
if not __debug__:
    raise RuntimeError("Keep assertions enabled.")
import argparse
import json
from collections import Counter, deque
from fractions import Fraction


def macros(a):
    if a < 1:
        raise ValueError("a must be a positive integer")
    return 2*a + 1, a+1


def xstep(x, ell, m):
    # Evaluate by integer nearest rounding, also valid for negative x.
    if x % ell == 0:
        return x//ell, 0
    return (m*x + ell//2)//ell, 1


def edge(a, state, j):
    # Evaluate an actual representative X=j and Y=m^s X+D.
    ell, m = macros(a)
    s, D = state
    u, b = xstep(j, ell, m)
    v, d = xstep(m**s*j+D, ell, m)
    h = s+d-b
    if h < 0:
        h, u, v = -h, v, u
    return h, v-m**h*u


def closed(m, s, D):
    return abs(D) < m**s


def system_rows(a, c):
    """All reachable states until first entry into the closed set."""
    if c == 0:
        raise ValueError("c must be nonzero")
    ell, m = macros(a)
    start = (0, c)
    todo, seen = deque([start]), {start}
    rows = {}
    while todo:
        z = todo.popleft()
        edges, pay, exit_count = Counter(), 0, 0
        for j in range(ell):
            y = edge(a, z, j)
            pay += int(z[0] == 0 and y[0] == 1)
            if closed(m, *y):
                exit_count += 1
            else:
                assert abs(y[1]) <= abs(z[1]) <= abs(c)
                edges[y] += 1
                if y not in seen:
                    todo.append(y)
                    seen.add(y)
        assert pay == 2*int(z[0] == 0 and z[1] % ell != 0)
        assert sum(edges.values()) + exit_count == ell
        rows[z] = (edges, pay, exit_count)
    # Finite check that every retained state has a path to the exit.
    good = {x for x, (_, _, n) in rows.items() if n}
    while good != seen:
        larger = good | {x for x, (row, _, _) in rows.items() if set(row) & good}
        if larger == good:
            raise ArithmeticError("reachable class without exit")
        good = larger
    return rows


def solve(a, c):
    """Solve (ell I - integer multiplicities) g = integer rewards."""
    ell, _ = macros(a)
    rows = system_rows(a, c)
    labels = sorted(rows)
    n = len(labels)
    A = []
    for x in labels:
        edges, pay, _ = rows[x]
        row = [Fraction(ell * int(x == y) - edges[y]) for y in labels]
        A.append(row + [Fraction(pay)])
    for j in range(n):
        u = next(i for i in range(j, n) if A[i][j])
        A[j], A[u] = A[u], A[j]
        p = A[j][j]
        A[j][j:] = [v/p for v in A[j][j:]]
        for i in range(n):
            if i == j or not A[i][j]:
                continue
            b = A[i][j]
            for k in range(j, n+1):
                A[i][k] -= b*A[j][k]
    g = {x: A[i][-1] for i, x in enumerate(labels)}
    for x, (row, pay, _) in rows.items():
        assert g[x] >= 0
        assert ell*g[x] == pay + sum(k*g[y] for y, k in row.items())
    return g


def direct(a, c, depth, g):
    """Direct paired integer evaluation, without reorientation during the word."""
    ell, m = macros(a)
    # A second implementation uses the signed remainder table.
    residues = tuple(((-m*j+a) % ell)-a for j in range(ell))

    def iterate(x):
        j = x % ell
        v, rem = divmod((m if j else 1)*x + residues[j], ell)
        assert rem == 0
        return v, int(j != 0)

    n = ell**depth
    tails, gaps, rewards = Counter(), 0, 0
    for x in range(n):
        X, Y = x, x+c
        signed = 0
        for _ in range(depth):
            X, u = iterate(X)
            Y, v = iterate(Y)
            new = signed + v - u
            rewards += int(signed == 0 and new != 0)
            signed = new
        if signed < 0:
            X, Y = Y, X
        if signed == 0:
            # The direct orientation can differ from the auxiliary chain at a tie.
            # The two continuations +/-D have identical expected reward.
            X, Y = min(X, Y), max(X, Y)
        s = abs(signed)
        D = Y - m**s*X
        gaps += s
        if not closed(m, s, D):
            if (s, D) not in g:
                assert s == 0 and (s, -D) in g
                D = -D
            tails[s, D] += 1
    assert gaps == rewards
    extra = sum((nwords*g[z] for z, nwords in tails.items()), Fraction(0))
    assert Fraction(gaps, n) + extra/n == g[0, c]
    return dict(depth=depth, words=n, gap_sum=gaps, departures=rewards,
                expected_future=str(extra/n), prefix_mean=str(Fraction(gaps, n)))


def case(a, c, depth):
    if depth < 0:
        raise ValueError("negative depth")
    ell, m = macros(a)
    g = solve(a, c)
    mean = g[0, c]
    assert mean == solve(a, -c)[0, -c]
    if abs(c) == 1:
        assert mean == Fraction(2, a+2)
    return dict(a=a, ell=ell, m=m, c=c, active_states=len(g),
                E_M=str(mean), pi_times_kappa_squared=str(ell*ell*mean**2/(ell-1)),
                direct=direct(a, c, depth, g))


def tests():
    checked_closed = 0
    for a in range(1, 9):
        ell, m = macros(a)
        for s in range(4):
            for D in range(1-m**s, m**s):
                for j in range(ell):
                    assert closed(m, *edge(a, (s, D), j))
                    checked_closed += 1
    for a in range(1, 65):
        for c in [-1, 1]:
            assert solve(a, c)[0, c] == Fraction(2, a+2)
    examples = [case(a, c, 4) for a in range(1, 7) for c in (-12, -3, -1, 1, 3, 12)]
    examples.extend(case(a, c, 4) for a, c in [(1, 25), (2, -25), (7, 17), (8, -21)])
    return dict(closed_transitions=checked_closed, adjacent_offsets_checked=128,
                adjacent_parameter_range=[1, 64], direct_words=sum(z['direct']['words'] for z in examples),
                interpretation="pi_times_kappa_squared = pi * kappa(c)^2. All numbers are exact.",
                cases=examples)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--a", type=int, default=1)
    cli.add_argument("--c", type=int, default=1)
    cli.add_argument("--depth", type=int, default=4)
    cli.add_argument("--self-test", action="store_true")
    args = cli.parse_args()
    print(json.dumps(tests() if args.self_test or len(sys.argv)==1 else case(args.a, args.c, args.depth), indent=2))
