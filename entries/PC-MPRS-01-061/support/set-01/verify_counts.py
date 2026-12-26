"""Exact prefix counts, density and extremal digit-weight checks for OEIS A116081."""
from fractions import Fraction
import json


def residue_count(n, modulus, residues):
    q, r = divmod(n, modulus)
    return q * len(residues) + sum(a <= r for a in residues)


def last_nonzero_set_count(n, allowed):
    total = 0
    while n:
        n, last = divmod(n, 10)
        total += len(allowed) * n + sum(x <= last for x in allowed)
    return total


def counts(n):
    c = [0] * 10
    c[3] = residue_count(n, 20, [7, 13])
    c[4] = residue_count(n, 20, [2, 18])
    c[7] = residue_count(n, 20, [3, 17])
    c[9] = residue_count(n, 10, [9]) + residue_count(n, 100, [30, 70])
    c[5] = last_nonzero_set_count(n, [5])
    c[6] = last_nonzero_set_count(n, [2, 4, 6, 8]) - c[4]
    c[1] = last_nonzero_set_count(n, [1, 3, 7, 9]) - c[3] - c[7] - c[9]
    return c


def main():
    observed = [0] * 10
    for n in range(1, 100_001):
        u = n
        while u % 10 == 0:
            u //= 10
        d = pow(u, n, 10)
        if n <= 400:
            full = n**n
            while full % 10 == 0:
                full //= 10
            assert full % 10 == d
        observed[d] += 1
        assert counts(n) == observed
    weights = {}
    sets = {1: [1, 3, 7, 9], 5: [5], 6: [2, 4, 6, 8]}
    for d, allowed in sets.items():
        weights[d] = [9 * sum(x <= r for x in allowed) - len(allowed)*r for r in range(10)]
        assert sum(weights[d]) == 0
    assert weights[1] == [-a-b for a, b in zip(weights[5], weights[6])]
    density = [0,112,0,90,90,100,310,90,0,108]
    assert sum(density) == 900 and sum(density)-3 == 897
    million = counts(10**6)
    assert million == [0,124445,0,100000,100000,111111,344444,100000,0,120000]
    periodic_ranges = {}
    for d in [3, 4, 7, 9]:
        all_errors = [counts(n)[d]-Fraction(n*density[d],900) for n in range(101)]
        periodic_ranges[d] = [str(min(all_errors)), str(max(all_errors))]
    print(json.dumps({"prefixes_compared": 100000, "direct_integer_powers": 400,
                      "densities_numerator_denominator_900": density, "counts_at_a_million": million,
                      "nine_times_weight": weights, "bounded_prefix_error_ranges": periodic_ranges}, indent=2))


if __name__ == "__main__":
    main()
