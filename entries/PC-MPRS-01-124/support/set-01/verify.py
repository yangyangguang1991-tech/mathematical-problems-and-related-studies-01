"""Exact arithmetic checks for the five- and four-term real-zero results."""

import argparse
from collections import Counter
from fractions import Fraction
import json
from math import isqrt


def multiply_xy(left, right):
    terms = Counter()
    for (i, j), a in left.items():
        for (p, q), b in right.items():
            terms[i + p, j + q] += a * b
    return {power: value for power, value in terms.items() if value}


def gaussian_product(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gaussian_power(a, n):
    result = (1, 0)
    for _ in range(n):
        result = gaussian_product(result, a)
    return result


def substitute(terms, a, b):
    """X=a*U*Z, Y=b*Z/U. Linear map of exponent pairs is injective."""
    output = {}
    for (i, j), coefficient in terms.items():
        scalar = gaussian_product(gaussian_power(a, i), gaussian_power(b, j))
        output[i - j, i + j] = tuple(coefficient * v for v in scalar)
    return output


def check_identities():
    first = {(1, 0): 1, (0, 1): 1, (0, 0): -2}
    second = {(1, 1): 1, (1, 0): 1, (0, 1): 1, (0, 0): 2}
    terms = multiply_xy(first, second)
    assert terms == {(2, 0): 1, (0, 2): 1, (2, 1): 1, (1, 2): 1, (0, 0): -4}
    assert substitute(terms, (1, 0), (2, 0)) == {
        (2, 2): (1, 0), (-2, 2): (4, 0), (1, 3): (2, 0),
        (-1, 3): (4, 0), (0, 0): (-4, 0),
    }
    centered = substitute(terms, (1, 1), (1, 1))
    assert centered == {
        (2, 2): (0, 2), (-2, 2): (0, 2), (1, 3): (-2, 2),
        (-1, 3): (-2, 2), (0, 0): (-4, 0),
    }
    value_at_zero = tuple(map(sum, zip(*centered.values())))
    assert value_at_zero == (-8, 8)
    odd_family = {key: (-value[0], -value[1]) for key, value in centered.items()}
    for (x, y), (a, b) in centered.items():
        key = (x + 4, y)
        c, d = odd_family.get(key, (0, 0))
        odd_family[key] = (a + c, b + d)
    assert odd_family.pop((2, 2)) == (0, 0)
    assert all(v != (0, 0) for v in odd_family.values())
    assert sorted(x for x, _ in odd_family) == [-2, -1, 0, 1, 3, 4, 5, 6]
    rates = [(-8, -8), (-2, 4), (4, -2), (0, 0)]
    moments = []
    for n in range(4):
        weights = [gaussian_product((c, 0), gaussian_power(rate, n))
                   for c, rate in zip((1, 4, 4, -9), rates)]
        moments.append(tuple(map(sum, zip(*weights))))
    assert moments == [(0, 0), (0, 0), (0, 0), (1440, -1440)]
    # Strict rational bounds used in the monotonicity and phase arguments.
    assert 1 - Fraction(3, 4) ** 2 == Fraction(7, 16)
    assert 7 * 100 ** 2 > 1
    assert (Fraction(1, 4) - Fraction(1, 4) ** 3 / 6) ** 2 > Fraction(1, 20)
    return moments


def arctan_reciprocal(q, bits):
    """Two successive alternating partial sums enclosing arctan(1/q)."""
    total = Fraction(0)
    power, sign, j = q, 1, 0
    while True:
        total += Fraction(sign, (2 * j + 1) * power)
        power *= q * q
        j += 1
        sign = -sign
        remainder = Fraction(sign, (2 * j + 1) * power)
        if abs(remainder) < Fraction(1, 1 << bits):
            return tuple(sorted((total, total + remainder)))


def constants(bits):
    """Machin's identity for pi and A=atanh(1/sqrt(2)), with outward bounds."""
    p, q = arctan_reciprocal(5, bits + 6)
    r, s = arctan_reciprocal(239, bits + 6)
    pi = (16 * p - 4 * s, 16 * q - 4 * r)
    denominator = 1 << bits
    root_floor = isqrt(1 << (2 * bits - 1))
    root_low = Fraction(root_floor, denominator)
    root_high = Fraction(root_floor + 1, denominator)
    assert root_low ** 2 <= Fraction(1, 2) < root_high ** 2
    terms = sum((Fraction(1, (2 * j + 1) * (1 << j)) for j in range(bits)),
                Fraction(0))
    tail_bound = Fraction(2, (2 * bits + 1) * (1 << bits))
    radius = (root_low * terms, root_high * (terms + tail_bound))
    assert 3 < pi[0] < pi[1] < 4 and 0 < radius[0] < radius[1] < 1
    return pi, radius


def phase_certificate(pairs):
    if pairs < 0:
        raise ValueError("pairs must be nonnegative")
    if pairs == 0:
        return {"pairs": 0, "frequency": 1, "simple_zeros_on_R": 0,
                "simple_zeros_with_eight_terms": 1}
    bits = max(24, pairs.bit_length() + 12)
    while True:
        (pi_low, pi_high), (a_low, a_high) = constants(bits)
        lower = pairs * pi_low / a_high
        upper = pairs * pi_high / a_low
        near = (lower + upper) / 2 + Fraction(1, 2)
        frequency = near.numerator // near.denominator
        margin_low = frequency * a_low - pairs * pi_high
        margin_high = frequency * a_high - pairs * pi_low
        if -Fraction(1, 2) < margin_low <= margin_high < Fraction(1, 2):
            break
        bits *= 2
    assert frequency >= 3
    # Count the integers j with -4K < 8j+3 < 4K, including negative j.
    first_j = (-4 * pairs - 3) // 8 + 1
    last_j = (4 * pairs - 4) // 8
    assert first_j <= last_j and last_j - first_j + 1 == pairs
    assert 8 * (first_j - 1) + 3 <= -4 * pairs < 8 * first_j + 3
    assert 8 * last_j + 3 < 4 * pairs <= 8 * (last_j + 1) + 3
    return {"pairs": pairs, "frequency": frequency, "interval_bits": bits,
            "first_lobe": first_j, "last_lobe": last_j,
            "simple_zeros_on_R": 2 * pairs,
            "simple_zeros_with_eight_terms": 2 * pairs + 1}


def window_certificate(n, j):
    if n < 1 or not 0 <= j < n:
        raise ValueError("window N must be positive and 0 <= half-wave j < N")
    omega = 100 * n
    bounds = [Fraction(6 * j + d, 6 * omega) for d in (1, 5)]
    assert Fraction(j, omega) < bounds[0] < bounds[1] < Fraction(j + 1, omega)
    assert bounds[1] < Fraction(1, 100)
    return {"N": n, "frequency": omega, "half_wave": j,
            "time_bracket_in_units_of_pi": [str(v) for v in bounds]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=int, help="prescribe 2K simple real zeros")
    parser.add_argument("--window", type=int, default=37, help="number of half-waves")
    parser.add_argument("--index", type=int, default=0, help="zero-based half-wave")
    args = parser.parse_args()
    counts = [args.pairs] if args.pairs is not None else [0, 1, 2, 3, 10 ** 6, 10 ** 120]
    result = {"four_term_moments": check_identities(),
              "global": [phase_certificate(k) for k in counts],
              "window": window_certificate(args.window, args.index)}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
