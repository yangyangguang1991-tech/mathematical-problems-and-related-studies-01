"""Independent least-gap check for coprime odd abundant numbers with a <= X.

The first pass visits each qualifying odd product m <= X(X+G) exactly once.
The second pass seeks all coprime factors m=(u-v)(u+v) within the current gap.
"""

import argparse
import json
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path

from products import OddPrimes, verify


def sigma_odd(n, primes):
    value = n
    result = 1
    i = 0
    while value > 1:
        p = primes[i]
        if p * p > value:
            return result * (value + 1)
        if value % p == 0:
            power_sum = 1
            while value % p == 0:
                value //= p
                power_sum = power_sum * p + 1
            result *= power_sum
        i += 1
    return result


WHEEL = 64 * 3 * 5 * 7
QUADRATIC_RESIDUES = frozenset(i * i % WHEEL for i in range(WHEEL))


@lru_cache(None)
def center_jumps(m_mod):
    # Common factors of u and m would give a common factor of u-v and u+v.
    shared = gcd(m_mod, WHEEL)
    allowed = [
        u for u in range(WHEEL)
        if gcd(u, shared) == 1 and (u * u - m_mod) % WHEEL in QUADRATIC_RESIDUES
    ]
    if not allowed:
        return None
    jump = [0] * WHEEL
    next_allowed = WHEEL + allowed[0]
    allowed_set = set(allowed)
    for u in range(WHEEL - 1, -1, -1):
        jump[u] = next_allowed - u
        if u in allowed_set:
            next_allowed = u
    # jump[r] is the positive distance to the next permissible center.
    return jump


def minimum_gap(bound, initial_gap, seed=None, collect_frontier=False):
    if bound < 1 or initial_gap < 2:
        raise ValueError("A positive range and a gap of at least 2 are required")
    cap = bound * (bound + initial_gap)
    best = initial_gap
    half_square = (best // 2) ** 2
    primes = OddPrimes()
    winners = set()
    all_abundant = []
    if seed is not None:
        a, b = seed
        assert 0 < a <= bound and b - a == initial_gap
        assert a % 2 and b % 2 and gcd(a, b) == 1
        assert sigma_odd(a, primes) > 2 * a and sigma_odd(b, primes) > 2 * b
    counts = dict(products_with_possible_center=0, wheel_centers=0, squared_differences=0, coprime_pairs=0)

    def inspect(m):
        nonlocal best, half_square
        u = isqrt(m - 1) + 1
        if u * u - m > half_square:
            return
        counts["products_with_possible_center"] += 1
        jumps = center_jumps(m % WHEEL)
        if jumps is None:
            return
        u += jumps[(u - 1) % WHEEL] - 1
        residue = u % WHEEL
        e = u * u - m
        while e <= half_square:
            counts["wheel_centers"] += 1
            v = isqrt(e)
            if v and v * v == e:
                counts["squared_differences"] += 1
                a, b = u - v, u + v
                if a <= bound and gcd(a, b) == 1:
                    counts["coprime_pairs"] += 1
                    sa = sigma_odd(a, primes)
                    if sa > 2 * a:
                        sb = sigma_odd(b, primes)
                        if sb > 2 * b:
                            pair = (a, b, sa, sb)
                            if collect_frontier:
                                all_abundant.append(pair)
                            if 2 * v < best:
                                winners.clear()
                                best = 2 * v
                                if not collect_frontier:
                                    half_square = v * v
                            if 2 * v == best:
                                winners.add(pair)
            step = jumps[residue]
            e += step * (2 * u + step)
            u += step
            residue = (residue + step) % WHEEL

    census = verify(bound, 4, 1, product_cap=cap, inspect_product=inspect)
    assert census["cap"] == cap
    if seed is not None:
        assert winners
        if best == initial_gap:
            assert any((a, b) == seed for a, b, _, _ in winners)
    result = {
        "X": bound, "initial_gap": initial_gap, "initial_product_cap": cap,
        "minimum_gap_within_search": best if winners else None,
        "winners_a_b_sigma_a_sigma_b": sorted(winners), "factor_search": counts,
        "unique_product_census": census,
    }
    if collect_frontier:
        assert len(all_abundant) == len(set(all_abundant))
        frontier = []
        record = initial_gap + 1
        for a, b, sa, sb in sorted(all_abundant):
            if b - a < record:
                record = b - a
                frontier.append((a, b, record))
        result["abundant_pairs_with_gap_at_most_initial"] = sorted(all_abundant)
        result["strict_records_a_b_gap"] = frontier
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=10**22)
    parser.add_argument("--gap", type=int, default=1297781794732)
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--frontier", action="store_true",
                        help="keep the initial gap fixed and list every abundant pair and record")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.test:
        # a,b may include odd ordinary abundant integers sharing factors.  Check all filters
        # using products of lower abundancy separately in the core enumerator's test.
        for m in range(1, 1000, 2):
            jumps = center_jumps(m % WHEEL)
            direct = [u for u in range(1, 200) if gcd(u, gcd(m, WHEEL)) == 1
                      and (u * u - m) % WHEEL in QUADRATIC_RESIDUES]
            got = []
            if jumps is not None:
                u = jumps[0]
                while u < 200:
                    got.append(u)
                    u += jumps[u % WHEEL]
            assert direct == got
    seed = (6973721041869150384393, 6973721043166932179125)
    if args.bound < seed[0] or args.gap != seed[1] - seed[0]:
        seed = None
    answer = minimum_gap(args.bound, args.gap, seed=seed, collect_frontier=args.frontier)
    rendered = json.dumps(answer, indent=2) + "\n"
    if args.output is not None:
        args.output.write_text(rendered, encoding="utf8")
    print(rendered, end="")
