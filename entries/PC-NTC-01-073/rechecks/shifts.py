"""Finite tests for the exceptional index and the divisor matrix. Python 3.11+."""
from math import gcd, lcm
from fractions import Fraction

def order_free_part(x, b):
    h = 0
    while x % b == 0:
        h += 1
        x //= b
    return h, x

def read_block(n, B, k):
    # Independent extraction. Double the inspected width until a nonzero
    # digit survives and the full block above the zeros is known.
    ell = k + 1
    while True:
        modulus = B**ell
        value = sum(pow(n+i, n, modulus) for i in range(3)) % modulus
        if value:
            z, unit = order_free_part(value, B)
            if z+k <= ell:
                return unit % (B**k)
        ell *= 2

def prime_divisors(x):
    return [p for p in range(2, x+1) if x%p == 0 and all(p%d for d in range(2,p))]

def check():
    comparisons = 0
    rows = 0
    for b in (2,3,4,6,10,12,15,18,30):
        D = lcm(4, *(p*(p-1) for p in prime_divisors(b)))
        D0 = D*lcm(*range(1,13))
        for J in range(2,13):
            divisors = [d for d in range(1,J+1) if J%d == 0]
            matrix = {}
            w, unit = order_free_part(2*D0//J, b)
            delta = (-unit)%(b**J) - (-unit*(1+b**(J-1)))%(b**J)
            assert delta != 0
            for h in range(36,36+J):
                M = D0*b**h
                Mp = M*(1+b**(J-1))
                actual = []
                for a in divisors:
                    x = read_block(M//J-1, b**a, J//a)
                    y = read_block(Mp//J-1, b**a, J//a)
                    actual.append(Fraction(x-y, delta))
                    comparisons += 1
                assert actual == [int((h+w)%a == 0) for a in divisors]
                matrix[gcd(h+w,J)] = actual
                rows += 1
            for index, d in enumerate(divisors):
                assert matrix[d][index] == 1 and not any(matrix[d][index+1:])
            for j in range(1,J+1):
                for a in range(1,j+1):
                    if j%a:
                        continue
                    for t in range(-7,8):
                        if t == -1 and j == J:
                            continue
                        x = read_block(M//j+t, b**a, j//a)
                        y = read_block(Mp//j+t, b**a, j//a)
                        assert x == y, (b,J,j,a,t)
                        comparisons += 1
    print("Block comparisons:",comparisons)
    print("Divisor rows:",rows)
    print("All sampled identities hold. These are finite tests only.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check()
