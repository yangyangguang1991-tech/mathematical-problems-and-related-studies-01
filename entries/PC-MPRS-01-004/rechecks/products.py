"""Exact independent check for odd n with sigma(n(n+2))/(n(n+2)) >= a/b.

Uses maxima over exponent partitions to bound a tail.  Default: n <= 10^22,
a/b=4.  No imported results or finite prime cutoff.  Standard Python 3.
"""

import argparse
import json
from math import isqrt


class OddPrimes:
    def __init__(self):
        self.primes = [3]

    def __getitem__(self, i):
        primes = self.primes
        candidate = primes[-1] + 2
        while len(primes) <= i:
            root = isqrt(candidate)
            for p in primes:
                if p > root:
                    primes.append(candidate)
                    break
                if candidate % p == 0:
                    break
            else:
                primes.append(candidate)
            candidate += 2
        return primes[i]


class TailBounds:
    """Maxima of abundancy for integers supported on primes at or above p_i."""

    def __init__(self, primes, limit):
        self.primes = primes
        self.rank = (limit - 1).bit_length()
        self.envelopes = {}
        self.shapes = 0

    def __getitem__(self, i):
        if i in self.envelopes:
            return self.envelopes[i]
        # slots[j] is ultimately the exact maximum over m <= 2**j.
        buckets = [(1, 1)] * (self.rank + 1)
        global_limit = 1 << self.rank
        # Obtain ample consecutive primes up front, with no bound on their size.
        # Even a product of rank+1 factors >=2 would exceed global_limit.
        self.primes[i + self.rank]
        primes = self.primes.primes
        visited = 0

        def shapes(j, previous_exponent, value, sigma):
            nonlocal visited
            visited += 1
            slot = (value - 1).bit_length()
            top, bottom = buckets[slot]
            if sigma * bottom > top * value:
                buckets[slot] = (sigma, value)
            p = primes[j]
            power = 1
            sigma_power = 1
            for exponent in range(1, previous_exponent + 1):
                power *= p
                next_value = power * value
                if next_value > global_limit:
                    return
                sigma_power += power
                shapes(j + 1, exponent, next_value, sigma * sigma_power)

        shapes(i, self.rank, 1, 1)
        self.shapes += visited
        for j in range(1, len(buckets)):
            p, q = buckets[j - 1]
            r, s = buckets[j]
            if p * s > q * r:
                buckets[j] = (p, q)
        self.envelopes[i] = buckets
        return buckets


class LeastFactor:
    def __init__(self):
        self.table = [0, 1]

    def resize(self, high):
        if high < len(self.table):
            return
        limit = max(high, 2 * len(self.table))
        table = list(range(limit + 1))
        for p in range(2, isqrt(limit) + 1):
            if table[p] != p:
                continue
            for n in range(p * p, limit + 1, p):
                if table[n] == n:
                    table[n] = p
        self.table = table


def verify(n_bound, numerator, denominator, *, product_cap=None, inspect_product=None):
    if n_bound < 1 or denominator <= 0 or numerator <= denominator:
        raise ValueError("n_bound >= 1 and a/b > 1 are required")
    last_odd = n_bound if n_bound % 2 else n_bound - 1
    cap = last_odd * (last_odd + 2) if product_cap is None else product_cap
    primes = OddPrimes()
    bounds = TailBounds(primes, cap)
    smallest_factor = LeastFactor()
    is_even_square = {j * j % 256 for j in range(0, 256, 2)}
    nodes = eligible_prefixes = unique_candidates = exact_squares = 0
    smallest = cap + 1
    greatest_processed_prime = 0
    matches = []

    def descend(index, value, sigma, last_prime):
        nonlocal nodes, eligible_prefixes, unique_candidates, exact_squares
        nonlocal smallest, greatest_processed_prime
        nodes += 1
        available = cap // value
        if denominator * sigma >= numerator * value:
            eligible_prefixes += 1
            smallest = min(smallest, value)
            smallest_factor.resize(available)
            for cofactor in range(1, available + 1, 2):
                if cofactor > 1 and smallest_factor.table[cofactor] <= last_prime:
                    continue
                unique_candidates += 1
                square = value * cofactor + 1
                if inspect_product is not None:
                    inspect_product(square - 1)
                if square % 256 not in is_even_square:
                    continue
                exact_squares += 1
                center = isqrt(square)
                if center * center == square:
                    matches.append(center - 1)
            return
        exponent_slot = (available - 1).bit_length()
        while True:
            p = primes[index]
            if p > available:
                return
            tail_numerator, tail_denominator = bounds[index][exponent_slot]
            if denominator * sigma * tail_numerator < numerator * value * tail_denominator:
                return
            greatest_processed_prime = max(greatest_processed_prime, p)
            power = 1
            divisor_sum = 1
            while True:
                power *= p
                if power > available:
                    break
                divisor_sum += power
                descend(index + 1, value * power, sigma * divisor_sum, p)
            index += 1

    descend(0, 1, 1, 1)
    return {
        "bound": n_bound, "last_odd": last_odd, "cap": cap,
        "numerator": numerator, "denominator": denominator, "nodes": nodes,
        "eligible_prefixes": eligible_prefixes, "distinct_qualifying_products": unique_candidates,
        "isqrt_tests_after_mod256": exact_squares, "smallest_qualifying_odd": smallest if eligible_prefixes else None,
        "hits": sorted(matches), "largest_branched_prime": greatest_processed_prime,
        "envelopes": len(bounds.envelopes), "compressed_shapes_examined": bounds.shapes,
    }


def check_small():
    # Exhaustive direct divisor sieve, including exact equality at sigma(945)/945.
    bound = 300
    last_odd = bound - 1
    cap = last_odd * (last_odd + 2)
    sigma = [0] * (cap + 1)
    for divisor in range(1, cap + 1):
        for target in range(divisor, cap + 1, divisor):
            sigma[target] += divisor
    for a, b in ((2, 1), (3, 2), (1920, 945), (4, 1)):
        answer = verify(bound, a, b)
        odd_products = [u for u in range(1, cap + 1, 2) if b * sigma[u] >= a * u]
        true_hits = [n for n in range(1, bound + 1, 2) if b * sigma[n * (n + 2)] >= a * n * (n + 2)]
        assert answer["distinct_qualifying_products"] == len(odd_products)
        assert answer["hits"] == true_hits
        assert answer["smallest_qualifying_odd"] == (odd_products[0] if odd_products else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=10**22)
    parser.add_argument("--numerator", type=int, default=4)
    parser.add_argument("--denominator", type=int, default=1)
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.test:
        check_small()
        print("Brute-force divisor-sieve tests passed.")
    print(json.dumps(verify(args.bound, args.numerator, args.denominator), indent=2))
