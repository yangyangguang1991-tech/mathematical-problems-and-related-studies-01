"""Exact finite checks accompanying the threshold and multiplicity theorems.

Run with Python 3.10+ from any directory. Only the standard library is used.
All threshold decisions in this file use integers or fractions.
"""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import product
import json
from math import isqrt, prod
from pathlib import Path


def partitions(total, ceiling):
    if total == 0:
        yield ()
    for part in range(min(total, ceiling), 0, -1):
        for rest in partitions(total - part, part):
            yield (part,) + rest


def joint_counts(limit):
    """Coefficient table in total size, number of parts, number of distinct sizes."""
    rows = [Counter() for _ in range(limit + 1)]
    rows[0][0, 0] = 1
    for size in range(1, limit + 1):
        for n in range(limit, size - 1, -1):
            for mult in range(1, n // size + 1):
                for (parts, distinct), count in rows[n - size * mult].items():
                    rows[n][parts + mult, distinct + 1] += count
    return rows


def bounded_excess(length, budget):
    if length == 0:
        yield ()
        return
    for excess in range(budget + 1):
        for rest in bounded_excess(length - 1, budget - excess):
            yield (excess + 1,) + rest


def finite_rational_gf(limit, slope, shift):
    """Compute the coefficient for slope below one by summing over positive gaps between successive sizes."""
    ways = [int(shift >= 0)] + [0] * limit
    delta = 1 - slope
    for d in range(1, int(shift // delta) + 1):
        budget = int((shift - d * delta) // 1)
        for multiplicities in bounded_excess(d, budget):
            row = [1] + [0] * limit
            for i in range(d):
                step = sum(multiplicities[i:])
                new = [0] * (limit + 1)
                for n in range(step, limit + 1):
                    new[n] = row[n - step] + new[n - step]
                row = new
            for n in range(limit + 1):
                ways[n] += row[n]
    return ways


def factor_patterns(m, minimum=2):
    if m == 1:
        yield ()
        return
    for h in range(minimum, isqrt(m) + 1):
        if m % h == 0:
            for rest in factor_patterns(m // h, h):
                yield (h,) + rest
    if m >= minimum:
        yield (m,)


@lru_cache(maxsize=None)
def profile_count(pattern, limit):
    """Coefficient of the product of local polynomials 1+q^j+sum_h x_h q^(hj)."""
    target = Counter(pattern)
    entries = sorted(target.items())
    profiles = list(product(*(range(count + 1) for _, count in entries)))
    zero = tuple(0 for _ in entries)
    dp = {c: [int(c == zero)] + [0] * limit for c in profiles}
    for j in range(1, limit + 1):
        for c in reversed(profiles):
            row = dp[c]
            for n in range(limit, j - 1, -1):
                row[n] += row[n - j]
                for i, (h, _) in enumerate(entries):
                    if c[i] > 0 and h * j <= n:
                        previous = c[:i] + (c[i] - 1,) + c[i + 1:]
                        row[n] += dp[previous][n - h * j]
    return dp[profiles[-1]]


def total(row, predicate):
    return sum(count for (parts, distinct), count in row.items() if predicate(parts, distinct))


def main():
    limit, enum_limit = 100, 32
    joint = joint_counts(limit)
    products = [Counter() for _ in range(enum_limit + 1)]
    conjugates = 0
    for n in range(enum_limit + 1):
        observed = Counter()
        for partition in partitions(n, n):
            multiplicities = Counter(partition)
            parts, distinct = len(partition), len(multiplicities)
            observed[parts, distinct] += 1
            products[n][prod(multiplicities.values())] += 1
            if partition:
                conjugate = {sum(x >= j for x in partition) for j in range(1, partition[0] + 1)}
                assert max(conjugate) - len(conjugate) == parts - distinct
            conjugates += 1
        assert joint[n] == observed

    for m in range(1, 41):
        patterns = list(factor_patterns(m))
        maximal = max(map(len, patterns))
        top = [p for p in patterns if len(p) == maximal]
        assert len(top) == 1 and all(all(h % d for d in range(2, isqrt(h) + 1)) for h in top[0])
        series = [profile_count(pattern, enum_limit) for pattern in patterns]
        for n in range(enum_limit + 1):
            assert sum(row[n] for row in series) == products[n][m]

    sample_file = Path(__file__).with_name("oeis_samples.json")
    samples = json.loads(sample_file.read_text(encoding="utf-8"))
    samples_checked = 0
    for column, entry in samples.items():
        m = int(column)
        assert entry["offset"] == 0
        values = entry["coefficients"]
        assert [products[n][m] for n in range(len(values))] == values
        samples_checked += len(values)

    subcritical = ((Fraction(-1), Fraction(6)), (Fraction(1, 3), Fraction(7, 3)),
                   (Fraction(1, 2), Fraction(5, 2)), (Fraction(3, 4), Fraction(1)),
                   (Fraction(1, 2), Fraction(-1)), (Fraction(0), Fraction(0)),
                   (Fraction(-3), Fraction(4)))
    for slope, shift in subcritical:
        counted = [total(row, lambda l, d: l - slope*d <= shift) for row in joint]
        assert counted == finite_rational_gf(limit, slope, shift)

    plateau_checks = 0
    for slope in (Fraction(3, 2), Fraction(2), Fraction(7, 4)):
        for step in (-2, -1, 0, 1, 2):
            shift = Fraction(step, slope.denominator)
            for n, row in enumerate(joint[1:], 1):
                tweak = Fraction(1, 2 * n * slope.denominator)
                # D<=sqrt(2n), and here 0<tweak*D<1/denominator.
                for (l, d) in row:
                    assert d > 0 and tweak*d < Fraction(1, slope.denominator)
                    inclusive = (l - slope*d <= shift)
                    strict = (l - slope*d < shift)
                    assert (l - (slope+tweak)*d <= shift) == inclusive
                    assert (l - (slope-tweak)*d <= shift) == strict
                plateau_checks += 1

    denominator = 10**10
    low = Fraction(isqrt(2 * denominator**2), denominator)
    high = low + Fraction(1, denominator)
    assert low**2 < 2 < high**2
    sqrt_counts = {}
    for shift in (Fraction(-1, 2), Fraction(0), Fraction(2, 3)):
        for n, row in enumerate(joint):
            count = 0
            for (l, d), multiplicity in row.items():
                t = l - shift
                exact = t <= 0 or t*t <= 2*d*d
                assert (t <= low*d) == exact == (t <= high*d)
                count += exact*multiplicity
            if n == limit:
                sqrt_counts[str(shift)] = count

    assert sum(joint[100].values()) == 190569292
    symmetric = total(joint[100], lambda l, d: l <= 2*d)
    assert symmetric == 51872700
    result = {"partition_range": [0, limit], "explicit_partitions_including_empty": conjugates,
              "last_enumerated_n": enum_limit, "multiplicity_product_columns": 40,
              "enumerated_OEIS_terms": samples_checked,
              "subcritical_gf_matches": len(subcritical) * len(joint),
              "rational_plateau_triples": plateau_checks,
              "E_sqrt2_shift_at_100": sqrt_counts, "E_2_0_at_100": symmetric}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
