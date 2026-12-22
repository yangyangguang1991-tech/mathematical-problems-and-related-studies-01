"""Exact minimax check using canonical odd factorizations and coprime splits."""

from bisect import bisect_left, bisect_right
from math import gcd, isqrt, prod


D = 1853070540093840001956842537745897243375
SMALLER = 42992210882647992875
W = 43102471402366385229
PRIMES = tuple(n for n in range(3, 112, 2)
               if all(n % i for i in range(2, isqrt(n) + 1)))


def census(limit):
    # Even a square-free integer with all these primes exceeds limit.
    assert prod(PRIMES[:25]) <= limit < prod(PRIMES[:26])
    assert PRIMES[24:26] == (101, 103)
    nodes = 0
    passing = []

    def extend(index, largest_exponent, value, sigma, exponents):
        nonlocal nodes
        nodes += 1
        if sigma > 4 * value:
            passing.append((value, sigma, exponents))
        prime = PRIMES[index]
        next_value = value
        next_factor_sum = 1
        for e in range(1, largest_exponent + 1):
            next_value *= prime
            if next_value > limit:
                break
            next_factor_sum = prime * next_factor_sum + 1
            extend(index + 1, e, next_value, sigma * next_factor_sum, exponents + (e,))

    extend(0, limit.bit_length(), 1, 1, ())
    return nodes, passing


def subset_values(factors):
    values = [(1, 1)]
    for p, e in factors:
        power = p**e
        full_sum = (power * p - 1) // (p - 1)
        values += [(v * power, s * full_sum) for v, s in values]
    return sorted(values)


def value_and_sigma(primes, powers):
    value = prod(p**e for p, e in zip(primes, powers))
    sigma = prod((p**(e + 1) - 1) // (p - 1) for p, e in zip(primes, powers))
    return value, sigma


def pettigrew_crt(moduli):
    modulus = prod(moduli)
    representative = 0
    for i, m in enumerate(moduli, 1):
        cofactor = modulus // m
        representative -= i * cofactor * pow(cofactor, -1, m)
    return representative % modulus


def main():
    limits = (W * W, (103 * D) // 101)
    assert W * W * 101 < D * 103
    for bound, expected_nodes in zip(limits, [767047, 768084]):
        total, passing = census(bound)
        assert total == expected_nodes and len(passing) == 1
        value, sigma, exponents = passing[0]
        assert value == D and exponents == (5, 3, 2, 2) + 19 * (1,)
        print('canonical census', bound, total, value, sigma)

    factors = tuple(zip(PRIMES, exponents))
    halves = [subset_values(factors[:11]), subset_values(factors[11:])]
    right_vals = [n for n, _ in halves[1]]
    lower = (D + W - 1) // W
    upper = isqrt(D)
    balanced_count = smaller_abundant = larger_abundant = 0
    passing_splits = []
    for left, left_sum in halves[0]:
        start = bisect_left(right_vals, (lower + left - 1) // left)
        stop = bisect_right(right_vals, upper // left)
        for right, right_sum in halves[1][start:stop]:
            a = left * right
            b = D // a
            sa = left_sum * right_sum
            sb = sigma // sa
            assert a <= b <= W and a * b == D and gcd(a, b) == 1
            assert sa * sb == sigma
            balanced_count += 1
            smaller_abundant += sa > 2 * a
            larger_abundant += sb > 2 * b
            if sa > 2 * a and sb > 2 * b:
                passing_splits.append((a, b, sa - 2 * a, sb - 2 * b))
    assert (balanced_count, smaller_abundant, larger_abundant) == (441, 209, 233)
    assert passing_splits == [(SMALLER, W, 7605578256526250, 44383963454211942)]
    assert isqrt(D + 1)**2 != D + 1
    assert isqrt(limits[1] + 1) == 43471427469480595389
    print('balanced, smaller abundant, larger abundant', balanced_count, smaller_abundant, larger_abundant)
    print('passing ordered-by-size splits', passing_splits)
    print('first odd integer of a possible abundant twin at least', isqrt(limits[1] + 1))

    second = 7 * D // 3
    nodes, second_hits = census(second)
    assert nodes == 819993 and sorted(v for v, s, e in second_hits) == [D, second]
    print('canonical census through second value', nodes, sorted(v for v, s, e in second_hits))
    inside = PRIMES[:len(exponents)]
    with_gap = inside[:-1] + (PRIMES[len(exponents)],)
    tests = [value_and_sigma(with_gap, exponents)]
    for i in range(len(exponents) - 1):
        if exponents[i] != exponents[i + 1]:
            altered = list(exponents)
            altered[i], altered[i + 1] = altered[i + 1], altered[i]
            tests.append(value_and_sigma(inside, altered))
    assert len(tests) == 4 and all(s < 4 * v for v, s in tests)
    print('strict deficiencies of nearest alternatives', [4 * v - s for v, s in tests])
    twin_lower = isqrt(second + 1)
    assert twin_lower == 65755845825439429173 and twin_lower**2 < second + 1
    print('improved odd-twin lower bound', twin_lower)

    first_block = 25 * prod(p for p in PRIMES if 7 <= p <= 29)
    second_block = prod(p for p in PRIMES if 31 <= p <= 107)
    four_start = pettigrew_crt([first_block, 64 * 109, 3**4 * second_block])
    odd_start = 1 + pettigrew_crt([3**6 * second_block, 2, first_block])
    assert four_start == 273577775111427826516290905242627173372401101374
    assert odd_start == 1858541709455485642731930288746016291535391373
    print('Pettigrew printed pages 12 and 20', four_start, odd_start, odd_start + 2)


if __name__ == '__main__':
    main()
