"""Certify Mishutka's four-abundant example, including all prime factors."""

from functools import lru_cache
from math import gcd, isqrt, prod


START = 13768970056300710033749423713477374
FACTORS = (
    {2: 1, 3: 1, 2294828342716785005624903952246229: 1},
    {5: 3, 7: 2, 11: 1, 19: 1, 29: 1, 31: 1, 37: 1, 41: 1, 43: 1, 59: 1,
     61: 1, 137: 1, 199: 1, 1869303667303: 1},
    {2: 8, 281: 1, 49411: 1, 53639: 1, 72218897506447026479: 1},
    {3: 4, 13: 1, 17: 1, 23: 1, 47: 1, 53: 1, 67: 1, 71: 1, 73: 1, 83: 1,
     107: 1, 109: 1, 113: 1, 12073: 1, 29274169: 1},
)
LUCAS = {
    1931001923: (2, [2, 3769, 256169]),
    392870065242043: (3, [2, 3, 3, 89, 127, 1931001923]),
    4789086095300504171: (2, [2, 5, 23, 53, 392870065242043]),
    2294828342716785005624903952246229: (2, [2, 2, 3, 7, 179, 23371, 1363603, 4789086095300504171]),
    16566827: (2, [2, 173, 47881]),
    157152920923: (2, [2, 3, 3, 17, 31, 16566827]),
    176954188959299: (2, [2, 563, 157152920923]),
    72218897506447026479: (7, [2, 11, 13, 1427, 176954188959299]),
    13015441: (11, [2, 2, 2, 2, 3, 3, 5, 18077]),
    1869303667303: (3, [2, 3, 3, 79, 101, 13015441]),
    29274169: (13, [2, 2, 2, 3, 7, 7, 11, 31, 73]),
}


@lru_cache(maxsize=None)
def prove_prime(p):
    if p < 2_000_000:
        assert p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))
        return
    a, factors = LUCAS[p]
    assert prod(factors) == p - 1 and pow(a, p - 1, p) == 1
    for q in set(factors):
        prove_prime(q)
        assert gcd(pow(a, (p - 1) // q, p) - 1, p) == 1


def odd_twin_midpoint_upper(n):
    residual = n + 1
    sigma_small = 1
    bound = 10000
    for d in range(2, bound + 1):
        local = 1
        while residual % d == 0:
            residual //= d
            local = local * d + 1
        sigma_small *= local
    k = 0
    size = residual
    while size >= bound + 1:
        size //= bound + 1
        k += 1
    numer = residual * sigma_small * (bound + 1)**k
    denom = (n + 1) * bound**k
    assert numer < 2 * denom
    return -((-numer * 10**6) // denom)


def main():
    expected = [27537940112601420067498847426954760, 27612095846000971008763861401600000,
                27583035894533654077864650498892800, 27633864196012315777009375091097600]
    for j, factors in enumerate(FACTORS):
        n = START + j
        for p in factors:
            prove_prime(p)
        assert prod(p**e for p, e in factors.items()) == n
        sigma = prod((p**(e + 1) - 1) // (p - 1) for p, e in factors.items())
        assert sigma == expected[j] and sigma > 2 * n
        print(j, n, sigma, sigma - 2 * n)
    for n in [93502981068073157423079636202375, 76728582876430878992529528245373]:
        print('odd-twin midpoint upper ratio (millionths)', n, odd_twin_midpoint_upper(n))


if __name__ == '__main__':
    main()
