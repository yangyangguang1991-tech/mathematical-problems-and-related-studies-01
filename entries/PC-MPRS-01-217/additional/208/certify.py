"""Exact base exponents and an independent doubling check for Du--Tang (39)--(40).

Python 3.9+, standard library. With --write, regenerate both pairs of CSV and JSON data files.
Without --write, compare newly computed bytes with the release copies.
"""
import argparse
import csv
import io
import json
from collections import Counter
from functools import lru_cache
from math import isqrt
from pathlib import Path


def primes_through(bound):
    sieve = bytearray(b"\1") * (bound + 1)
    for prime in range(2, isqrt(bound) + 1):
        if sieve[prime]:
            sieve[prime * prime::prime] = bytes((bound - prime * prime) // prime + 1)
    return [n for n in range(5, bound + 1) if sieve[n]]


def valuation(n):
    if not n:
        raise ValueError("an exact zero has infinite 2-adic valuation")
    return (n & -n).bit_length() - 1


class RegularPowers:
    """Compute [x^n]B_4(x)^s exactly using the logarithmic derivative."""

    def __init__(self, limit, pairs=False):
        self.limit = limit
        self.period = 12 if pairs else 8
        self.divisors = [0] * (limit + 1)
        for d in range(1, limit + 1):
            if (d % 2 if pairs else d % 4):
                for n in range(d, limit + 1, d):
                    self.divisors[n] += 2 * d if pairs else d

    @lru_cache(None)
    def power(self, s):
        values = [1]
        for n in range(1, self.limit + 1):
            total = s * sum(self.divisors[d] * values[n - d] for d in range(1, n + 1))
            value, remainder = divmod(total, n)
            assert not remainder
            values.append(value)
        return values

    def base(self, p):
        k = p - 1                         # the monic term j=p always works
        candidates = {}
        for j in range(p % self.period, p + 1, self.period):
            if j - 1 > k:
                break
            value = self.power(j)[(p - j) // self.period]
            candidates[j] = value
            k = min(k, j - 1 + valuation(value))
        bit = candidates.get(k + 1, 0) % 2
        return k, bit


def lifting_scalar(p, k, bit, alpha):
    modulus = 1 << (k + alpha - 1)
    if alpha == 1:
        return -pow(p, -1, modulus) % modulus
    return (pow(pow(p, -1, modulus), 1 << (alpha - 1), modulus)
            + bit * (modulus // 2)) % modulus


def base_table(limit=10000, pairs=False):
    powers = RegularPowers(limit // (12 if pairs else 8), pairs)
    rows = []
    for p in primes_through(limit):
        k, bit = powers.base(p)
        if pairs:
            predicted = (1, 0) if p % 12 == 1 else ((4, 1) if p % 24 == 5 else None)
            assert k >= p % 12 - 1
            if p % 12 == 7:
                assert (k == 6) == (p % 24 == 7)
        else:
            predicted = {1: (1, 0), 3: (2, 1), 5: (4, 1)}.get(p % 8)
            if p % 8 == 7:
                assert (k == 6) == (p % 16 == 7)
        if predicted:
            assert (k, bit) == predicted
        rows.append((p, k, bit, *(lifting_scalar(p, k, bit, a) for a in (1, 2, 8))))
    return rows


def direct_powers(maximum, limit, mask, pairs=False):
    """An independent partition product, then convolution modulo mask+1."""
    regular = [1] + [0] * limit
    for part in range(1, limit + 1):
        if pairs:
            for _ in range(2):
                for n in range(limit, part - 1, -1):
                    regular[n] = (regular[n] + regular[n - part]) & mask
        elif part % 4:
            for n in range(part, limit + 1):
                regular[n] = (regular[n] + regular[n - part]) & mask
    powers = {1: regular}
    square = [sum(regular[d] * regular[n - d] for d in range(n + 1)) & mask
              for n in range(limit + 1)]
    for s in range(3, maximum + 1, 2):
        last = powers[s - 2]
        powers[s] = [sum(square[d] * last[n - d] for d in range(n + 1)) & mask
                     for n in range(limit + 1)]
    return powers


def product(left, right, mask):
    columns = list(zip(*right))
    return [[sum(a * b for a, b in zip(row, col) if a and b) & mask
             for col in columns] for row in left]


def doubling_certificate(p, k, bit, largest=20, pairs=False):
    precision = k + largest          # includes a bit beyond the claimed modulus
    mask = (1 << precision) - 1
    period = 12 if pairs else 8
    powers = direct_powers(precision, p * precision // period, mask, pairs)
    degrees = [s for s in powers if not pairs or s % 3]
    D = pow(p, -1, mask + 1)

    def coeff(s, m):
        if m < s or (m - s) % period:
            return 0
        return powers[s][(m - s) // period]

    size = len(degrees)
    hecke = [[0] * size for _ in degrees]
    for col, s in enumerate(degrees):
        for row, j in enumerate(degrees):
            value = coeff(s, p * j) + (D * coeff(s, j // p) if j % p == 0 else 0)
            value -= sum(hecke[h][col] * coeff(degrees[h], j) for h in range(row))
            hecke[row][col] = value & mask
    identity = [[int(i == j) for j in range(size)] for i in range(size)]
    companion = [h + [(-D * x) & mask for x in ident] for h, ident in zip(hecke, identity)]
    companion += [ident + [0] * size for ident in identity]
    records = []
    for alpha in range(1, largest + 1):
        companion = product(companion, companion, mask)
        annihilator = [row[0] for row in companion[size:]]
        scaling = [row[0] for row in companion[:size]]
        K = k + alpha - 1
        observed = min(valuation(x) for x in annihilator if x)
        assert observed == K
        scalar = lifting_scalar(p, k, bit, alpha)
        assert all((x - (scalar if i == 0 else 0)) % (1 << K) == 0
                   for i, x in enumerate(scaling))
        if pairs and p == 5 and alpha >= 2:
            printed = 1 + 3 * (1 << (alpha + 1))
            assert (scaling[0] - printed) % (2 << K) == 1 << K
        leading = max(j for j, x in zip(degrees, annihilator) if x >> K & 1)
        records.append([alpha, K, scalar, leading])
    # Read the same Hecke polynomials by their linear recurrence for non-dyadic L.
    previous, current = [0] * size, [1] + [0] * (size - 1)
    other = []
    for e in range(1, 129):
        following = [(sum(x * y for x, y in zip(row, current)) - D * previous[i]) & mask
                     for i, row in enumerate(hecke)]
        L = e // 2
        if e % 2 == 0 and L & (L - 1):
            a = valuation(L)
            K = k + a
            mod = 1 << K
            correction = bit * (mod // 2) if a else 0
            scalar = (pow(-D, L, mod) + correction) % mod
            assert min(valuation(x) for x in current if x) == K
            assert all((x - (scalar if i == 0 else 0)) % mod == 0
                       for i, x in enumerate(following))
            other.append([L, K, scalar])
        previous, current = current, following
    return {"p": p, "k": k, "epsilon": bit, "checks": records, "other_even_powers": other}


def check_family(root, write, pairs):
    rows = base_table(pairs=pairs)
    buf = io.StringIO()
    dest = csv.writer(buf, lineterminator="\n")
    dest.writerow(("p", "k", "epsilon", "c_alpha1", "c_alpha2", "c_alpha8"))
    dest.writerows(rows)
    bases = {row[0]: row[1:3] for row in rows}
    examples = [5, 7, 11, 13, 17, 19, 23, 29, 31, 47, 71, 79, 103, 127, 131]
    reports = [doubling_certificate(p, *bases[p], pairs=pairs) for p in examples]
    hist = dict(sorted(Counter(row[1] for row in rows).items()))
    data = {"prime_limit": 10000, "primes_checked": len(rows), "histogram": hist,
            "columns_per_layer": ["alpha", "valuation", "scalar", "highest_obstruction_degree"],
            "doubling_certificates": reports}
    prefix = "pairs_" if pairs else ""
    files = {prefix + "bases.csv": buf.getvalue(),
             prefix + "doubling.json": json.dumps(data, indent=2, ensure_ascii=True) + "\n"}
    for name, content in files.items():
        path = root / name
        if write:
            path.write_bytes(content.encode())
        else:
            assert content.encode() == path.read_bytes(), name
    family = "Q2" if pairs else "b4"
    count = sum(len(x["checks"]) for x in reports)
    additional = sum(len(x["other_even_powers"]) for x in reports)
    print(f"{family}: {len(rows)} primes, {count} dyadic and {additional} other layers, k histogram {hist}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    write = parser.parse_args().write
    root = Path(__file__).resolve().parent
    for pairs in (False, True):
        check_family(root, write, pairs)


if __name__ == "__main__":
    main()
