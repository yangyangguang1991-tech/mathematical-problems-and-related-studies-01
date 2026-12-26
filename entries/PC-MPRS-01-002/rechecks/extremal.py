"""Least n coprime to six such that sigma(n) >= 4n, by finite integer checks."""

from fractions import Fraction
from itertools import accumulate, count, islice, product
from math import isqrt, prod
from operator import mul


def odd_primes_starting_at_five():
    for candidate in count(5, 2):
        if all(candidate % d for d in range(3, isqrt(candidate) + 1, 2)):
            yield candidate


def increment(p, level):
    denominator = (p ** (level + 1) - p) // (p - 1)
    return Fraction(denominator + 1, denominator)


def compare_power(value, exponent, bound):
    """Sign of positive value**exponent - bound using integers only."""
    difference = (value.numerator ** exponent * bound.denominator
                  - value.denominator ** exponent * bound.numerator)
    return (difference > 0) - (difference < 0)


def main():
    exponent = 5775
    primes = list(islice(odd_primes_starting_at_five(), 170))
    primorials = list(accumulate(primes, mul, initial=1))
    baseline = []
    ratios = []
    for level in range(1, 7):
        factors = [increment(p, level) for p in primes]
        prefixes = list(accumulate(factors, mul, initial=Fraction(1)))
        boundary = next(i for i, (p, f) in enumerate(zip(primes, factors))
                        if compare_power(f, exponent, Fraction(p)) <= 0)
        baseline.append(boundary)
        ratios.append(prefixes)

    assert baseline == [145, 10, 3, 2, 0, 0]
    base_number = prod(primorials[r] for r in baseline)
    base_ratio = prod(row[r] for r, row in zip(baseline, ratios))
    first_unused_prime = primes[baseline[0]]
    assert first_unused_prime == 857 and base_ratio < 4
    assert base_ratio * increment(first_unused_prime, 1) > 4
    # L/R bounds by a small fraction keep the two power tests inexpensive.
    close_ratio = Fraction(1493, 1494)
    assert base_ratio / 4 < close_ratio
    assert compare_power(close_ratio, exponent, Fraction(18, 857)) < 0
    assert (base_number * close_ratio.denominator**exponent
            > (10**185 + 1)**2 * close_ratio.numerator**exponent)

    def permitted_boundary(level, r):
        """The real penalty on one layer is strictly less than 18."""
        r0 = baseline[level - 1]
        row = ratios[level - 1]
        loss_ratio = row[r0] / row[r]
        threshold = Fraction(18 * primorials[r0], primorials[r])
        return compare_power(loss_ratio, exponent, threshold) < 0

    windows = [(136, 155), (8, 13), (2, 5), (1, 3), (0, 2), (0, 1)]
    for level, (lo, hi) in enumerate(windows, 1):
        assert permitted_boundary(level, lo) and permitted_boundary(level, hi)
        if lo:
            assert not permitted_boundary(level, lo - 1)
        assert not permitted_boundary(level, hi + 1)
    # A seventh layer entails retaining all three baseline-omitted copies of 5.
    last_three_factors = prod(increment(5, level) for level in (5, 6, 7))
    assert compare_power(last_three_factors, exponent, Fraction(5**3, 18)) < 0

    upper = base_number * first_unused_prime
    best_number, best_ratio, best_profile = upper, None, None
    tested = feasible = 0
    for profile in product(*(range(lo, hi + 1) for lo, hi in windows)):
        if any(a < b for a, b in zip(profile, profile[1:])):
            continue
        number = prod(primorials[r] for r in profile)
        if number > upper:
            continue
        tested += 1
        ratio = prod(row[r] for r, row in zip(profile, ratios))
        if ratio >= 4:
            feasible += 1
            if number <= best_number:
                best_number, best_ratio, best_profile = number, ratio, profile

    assert best_profile and best_ratio > 4
    print(f'base M = {base_number}')
    print(f'tested at or below the initial feasible upper bound = {tested}; feasible = {feasible}')
    print(f'least m = {best_number}')
    print(f'length = {len(str(best_number))}; layers = {best_profile}')
    print(f'rightmost primes per layer = {[primes[r - 1] if r else None for r in best_profile]}')
    print(f'surplus I(m)-4 = {best_ratio - 4}')
    lower = isqrt(best_number)  # ceil(sqrt(best_number+1))-1
    print(f'n lower bound = {lower}')
    print(f'first admissible n congruent to 5 (mod 6) = {lower + (5 - lower) % 6}')
    assert lower**2 <= best_number < (lower + 1)**2
    assert best_number > (10**185 + 1)**2


if __name__ == '__main__':
    main()
