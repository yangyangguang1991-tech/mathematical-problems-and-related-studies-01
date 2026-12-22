"""An explicit CRT witness splitting the known optimum A358412(4)."""

from fractions import Fraction
from math import isqrt, prod


def build():
    primes = [p for p in range(5, 854, 2)
              if all(p % d for d in range(3, isqrt(p) + 1, 2))]
    levels = (853, 37, 13, 7, 5)
    powers = [p ** sum(p <= end for end in levels) for p in primes]
    factors = [Fraction((p * power - 1) // (p - 1), power)
               for p, power in zip(primes, powers)]
    d = prod(powers)
    total_ratio = prod(factors)
    mod = 12 * d
    base = d * (11 * pow(d, -1, 12) % 12)

    # A prime power in group 1 enforces n = -2 on its component of the CRT.
    weights = [(-2 * (mod // power) * pow(mod // power, -1, power)) % mod
               for power in powers]
    ratios = [Fraction(1), Fraction(1)]
    groups = []
    for factor in factors:
        side = 0 if ratios[0] <= ratios[1] else 1
        groups.append(side)
        ratios[side] *= factor
    residue = base + sum(w for w, side in zip(weights, groups) if side)

    best = None
    for i, side in enumerate(groups):
        if side:
            continue
        for j, other in enumerate(groups):
            if not other:
                continue
            left = ratios[0] * factors[j] / factors[i]
            if not 2 < left < total_ratio / 2:
                continue
            n = (residue + weights[i] - weights[j]) % mod
            if best is None or n < best[0]:
                best = n, i, j

    assert best is not None
    n, i, j = best
    groups[i], groups[j] = 1, 0
    assert len(groups) == 145 and n % 12 == 11
    for side in range(2):
        core = prod(power for power, flag in zip(powers, groups) if flag == side)
        ratio = prod(f for f, flag in zip(factors, groups) if flag == side)
        assert (n + 2 * side) % core == 0 and ratio > 2
        print(f'core {side} = {core}')
        print(f'lower bound for I(n+{side * 2}) = {int(ratio * 10**9)} / 1000000000')
    assert (n + 1) % 12 == 0
    for offset in (-1, 3):
        odd = (n + offset) // 2
        assert (n + offset) % 4 == 2 and odd % 3 and all(odd % p for p in primes)
        cap, power = 0, 1
        while 854 * power <= odd:
            power *= 854
            cap += 1
        upper = Fraction(3, 2) * Fraction(854, 853)**cap
        assert upper < 2
        print(f'cap at n{offset:+d} = {cap}; upper times 10^6 less than '
              f'{int(10**6 * upper) + 1}')
    print(f'D6-pair swap indices and primes = {i},{j} and {primes[i]},{primes[j]}')
    print(f'odd start = {n}')
    print(f'digits = {len(str(n))}')


if __name__ == '__main__':
    build()
