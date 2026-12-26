"""Rational certificates for the two numerical gaps in lower.md."""
from fractions import Fraction as F
from math import isqrt


def log_bounds(x, n=36):
    assert x >= 1
    z = (x - 1) / (x + 1)
    low = 2 * sum(z**(2*k+1) / (2*k+1) for k in range(n))
    tail = 2 * z**(2*n+1) / ((2*n+1)*(1-z*z))
    return low, low + tail


C = F(661, 100)
l2, u2 = log_bounds(F(2))
l3, u3 = log_bounds(F(3))
l32, u32 = log_bounds(F(3, 2))
a0, a1 = l32/u2, u32/l2
b0, b1 = 1/u32, 1/l32
assert a0 > F(2, 9) and C > b1
R = 10**20
sq = F(1 + isqrt(73*R*R), R)
assert sq*sq > 73
_, ll = log_bounds((3+sq)/6)
gap = a0 * (C - b1) * 2*l3 - 1 - C*ll
rho = (a1-F(2, 9))*(C-b0)
exponent = (C + F(9)*rho)*u3
assert gap > F(24, 100000)
assert exponent < F(23)
print("PASS. Initial exponential decay rate exceeds 0.00024.")
print("PASS. Analytic exponent is below 23.")
print("Approximate bounds", float(gap), float(exponent))
