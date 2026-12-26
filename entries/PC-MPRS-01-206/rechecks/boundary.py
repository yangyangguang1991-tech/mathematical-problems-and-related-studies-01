"""Exact finite checks for the periodic boundary calculation. Python 3.11+."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
from collections import defaultdict


def psi(q):
    return q % 1 - F(1, 2)


def poles():
    count = 0
    # At every nonidentity g-th root z, 1/(1-z) = -sum(j*z**j)/g.
    # The sum over all nonidentity roots of z**t is g*[g divides t]-1.
    for g in range(1, 37):
        for n in range(2*g+1):
            root_sum = -F(sum(j*(g*((j-n) % g == 0)-1) for j in range(g)), g)
            for s in [0, F(1, 3), F(9, 10)]:
                y = F(n) + s
                assert root_sum - psi(y) == -g*psi(y/g)
                count += 1
    return count


def mobius(n):
    if n == 1:
        return 1
    return -sum(mobius(d) for d in range(1, n) if n % d == 0)


def grouping():
    count = 0
    for N in range(1, 9):
        H = [sum((F(1,j) for j in range(1,t+1)), F(0)) for t in range(N+1)]
        for k in range(2, 6):
            weights = defaultdict(F)
            for a in product(range(1, N+1), repeat=k):
                g = gcd(*a)
                weights[g] += F(g, prod(a))
                count += 1
            for g in range(1, N+1):
                W = sum(mobius(r)*(H[N//(g*r)]/r)**k for r in range(1, N//g+1))
                assert weights[g] == W/g**(k-1)
    return count


def means():
    count = 0
    for d in range(1, 65):
        for M in [1, 2, 6, 12, 60, 840, 2520, 27720]:
            a = gcd(d,M)
            for r in [0, -1]:
                period = d//a
                p = sum(psi(F(M*j+r,d)) for j in range(period))/period
                assert p == F(a,d)*psi(F(r,a))
                count += 1
    return count


if __name__ == '__main__':
    print('Root sums checked:', poles())
    print('Ordered tuples grouped by gcd:', grouping())
    print('Progression averages checked:', means())
