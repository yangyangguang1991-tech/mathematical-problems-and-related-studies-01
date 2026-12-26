"""Conditional laws of integer inverse-coordinate sums, using exact rational arithmetic."""
import argparse
from fractions import Fraction
from functools import lru_cache
import json
from math import gcd, lcm

from profile import factors, height_mass, local_height, prime


INFINITY = "infinity"


@lru_cache(maxsize=None)
def multiplicities(modulus):
    if modulus < 2:
        raise ValueError("each modulus must be at least two")
    sums = [set() for _ in range(modulus)]
    for x in range(1, modulus):
        if gcd(x, modulus) == 1:
            s = x + pow(x, -1, modulus)
            sums[s % modulus].add(s)
    return tuple(map(len, sums))


def near_two_mass(level, height):
    """Even traces near either branch point, level at least 5."""
    if height == INFINITY:
        return Fraction(1, 6 if level % 2 == 0 else 12)
    mass = Fraction(0)
    # j is the valuation of (n/2)^2-1. Each entry gives a finite height shift.
    for shift, j_parity, chance in [(0, 1, 1), (1, 0, Fraction(1, 2)), (2, 0, Fraction(1, 4))]:
        j = height - shift
        if j >= level and j % 2 == j_parity:
            mass += chance * Fraction(1, 2**(j-level+1))
    return mass


@lru_cache(maxsize=None)
def local_fiber(p, exponent, residue, height):
    """P(h_p=height | n = residue mod p^exponent), with exponent >= 1."""
    if exponent < 1 or not prime(p):
        raise ValueError("a positive exponent and a prime are required")
    if height != INFINITY and (not isinstance(height, int) or height < 0):
        raise ValueError("height must be nonnegative or infinity")
    modulus = p**exponent
    residue %= modulus
    if p != 2:
        if residue not in {2 % modulus, (-2) % modulus}:
            return Fraction(local_height(residue, p) == height)
        if height == INFINITY:
            return Fraction(p if exponent % 2 == 0 else 1, 2*(p+1))
        if height < exponent:
            return Fraction(0)
        return Fraction(p-1, (1 if height % 2 else 2)*p**(height-exponent+1))
    if residue % 2:
        return Fraction(height == 0)
    level = max(5, exponent)
    base_modulus = 2**level
    weight = Fraction(0)
    for a in range(residue, base_modulus, modulus):
        if a in {2, base_modulus-2}:
            weight += near_two_mass(level, height)
        else:
            # In a nonsingular class the discriminant valuation is below level.
            # Two further bits therefore fix its odd part modulo 8.
            count = sum(local_height(a+k*base_modulus, 2) == height for k in range(4))
            weight += Fraction(count, 4)
    return weight / (base_modulus // modulus)


def marked_probability(parity, observations, heights=None):
    """Probability conditional on any finite set of specified local heights.

    With the heights of all primes dividing lcm(2, observed moduli), positivity
    also decides compatibility with every full shape extending those heights.
    """
    if parity not in ("odd", "even"):
        raise ValueError("parity must be odd or even")
    heights = {} if heights is None else heights
    for p, h in heights.items():
        if not height_mass(parity, p, h):
            raise ValueError("a conditioning height has probability zero")
    if any(c < 2 or k not in (0, 1, 2) for c, k in observations.items()):
        raise ValueError("a mark must be 0, 1 or 2, with modulus at least two")
    period = lcm(2, *observations)
    power_factors = factors(period)
    checks = [(multiplicities(c), k) for c, k in observations.items()]
    probability = Fraction(0)
    supporting_residues = []
    for r in range(int(parity == "odd"), period, 2):
        if any(ms[r % len(ms)] != k for ms, k in checks):
            continue
        weight = Fraction(2, period)
        for p, e in power_factors.items():
            if p in heights:
                h = heights[p]
                weight *= local_fiber(p, e, r % (p**e), h) / height_mass(parity, p, h)
                if not weight:
                    break
        if weight:
            probability += weight
            supporting_residues.append(r)
    return probability, period, supporting_residues


def arguments_to_map(items, allow_infinite=False):
    mapping = {}
    for item in items:
        key, separator, value = item.partition("=")
        if not separator:
            raise ValueError("supply each constraint as KEY=VALUE")
        value = INFINITY if allow_infinite and value == INFINITY else int(value)
        key = int(key)
        if key in mapping and mapping[key] != value:
            raise ValueError("conflicting constraints on the same key")
        mapping[key] = value
    return mapping


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("parity", choices=["even", "odd"])
    parser.add_argument("--mark", action="append", default=[], metavar="MODULUS=COUNT")
    parser.add_argument("--height", action="append", default=[], metavar="PRIME=HEIGHT")
    opts = parser.parse_args()
    try:
        mass, period, residues = marked_probability(opts.parity, arguments_to_map(opts.mark),
                                                    arguments_to_map(opts.height, True))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({"probability":str(mass), "period":period,
                      "compatible_residues":residues}, indent=2))


if __name__ == "__main__":
    main()
