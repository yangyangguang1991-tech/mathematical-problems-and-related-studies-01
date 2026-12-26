"""Certified enclosure of the leading constant for the level c(n)=1.

Python 3 standard library.  All calculations, including rendered endpoints,
use integer arithmetic.  Execute from any directory.
"""
import json
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path


PRIME_LIMIT = 200_000
E_LIMIT = 40
GRID = 10**72


def ceil_div(n, d):
    return -(-n // d)


def scaled(x, grid, upper):
    return (ceil_div if upper else int.__floordiv__)(x.numerator * grid, x.denominator)


def decimal(x, upper, digits=10):
    scale = 10**digits
    n = scaled(x, scale, upper)
    a, b = divmod(n, scale)
    return f"{a}.{b:0{digits}d}"


def interval(lo, hi):
    return [decimal(lo, False, 55), decimal(hi, True, 55)]


def active_primes(n):
    sieve = bytearray([1]) * (n + 1)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n-p*p)//p+1)
    return [p for p in range(3, n+1, 4) if sieve[p]]


def local(p, e):
    if e == 0:
        return F(1)
    q = p**e
    if p == 2:
        denom = 1 if e <= 3 else q//8
        num = 1 if e <= 2 else 2 if e <= 4 else (q//16 + (-1)**(e-1))//3 + 3
    else:
        denom = (p-1)*(q//p)//2
        square_count = 1 + sum((p-1)*p**(h-1)//2 for h in range(e-2, 0, -2))
        num = (p-3)*(q//p)//2 + 2*square_count
    return F(num, denom)


def check_local(primes):
    counts = 0
    for p in [2] + primes:
        q, e = p, 1
        while q <= 512:
            points = [(x, pow(x, -1, q)) for x in range(1, q) if gcd(x, q) == 1]
            actual = F(len({(x+y) % q for x, y in points}), len({(x-y) % q for x, y in points}))
            assert actual == local(p, e)
            counts += 1
            q, e = q*p, e+1
    return counts


def v2(n):
    return (n & -n).bit_length()-1


def alternating(s,step):
    # Integer coefficients for the Euler transform through difference 249.
    # Quantize only after multiplying by each positive coefficient.
    from math import comb
    m = 250
    total = 0
    z = 2**m
    w = z
    for j in range(m):
        w -= comb(m,j)
        total += (-1)**j*w*GRID//(z*(1+step*j)**s)
    return F(total, GRID), F(total+m,GRID)+F(1,z)


def root_pair(a,b):
    x=F(isqrt(scaled(a,GRID**2,False)),GRID)
    y=F(isqrt(scaled(b,GRID**2,False))+1,GRID)
    assert x*x<=a<=b<=y*y
    return x,y


def product_envelopes(primes):
    m_upper = GRID
    for p in primes:
        den = p*(p-1)
        m_upper = ceil_div(m_upper*(den+1), den)
    m_upper = F(m_upper * PRIME_LIMIT, GRID * (PRIME_LIMIT-1))
    lo,hi=F(1),1+F(2,3**128)
    for s in (64,32,16,8,4,2):
        x,y = alternating(s,1)
        a,b = alternating(s,2)
        ratio = F(2**s-1,2**s-2)
        lo,hi = root_pair(lo*ratio*x/b,hi*ratio*y/a)
    return (m_upper,*root_pair(lo/2,hi/2))


def tilted(primes):
    s=620
    # Keep directed relative precision even for large factors and
    # multiply by (1000/5999)^s only after forming the product.
    u=GRID
    assert 2*s < PRIME_LIMIT
    for p in primes:
        if p>2*s:
            break
        v = pow(p-1,s)*p*2**(v2(p+1)-1)
        u = ceil_div(u*(v+pow(p+1,s)),v)
    w=F(u*1000**s,GRID*5999**s)
    assert w< F(12,10**52)
    return w


def maximum_products(primes, budget):
    # A prime beyond the kth cost-one prime can be replaced by a smaller,
    # unused cost-one prime whenever total cost is at most k.
    last = [p for p in primes if p % 8 == 3][budget-1]
    best = [F(1)]*(budget+1)
    for p in primes:
        if p > last:
            break
        jump = F(p+1,p-1)
        cost = v2(jump.numerator)-v2(jump.denominator)
        for j in range(budget, cost-1, -1):
            best[j] = max(best[j], best[j-cost]*jump)
    return best, last


def small_solutions(target, budget):
    # The proof excludes primes above 19 for these two targets.
    assert (target, budget) in [(F(2),1), (F(8,3),3)]
    solutions = []
    for size in range(1,budget+1):
        for subset in combinations((3,7,11,19), size):
            b, ratio = 1, F(1)
            for p in subset:
                b *= p
                ratio *= F(p+1,p-1)
            if ratio == target:
                solutions.append(b)
    return solutions


def main():
    primes = active_primes(PRIME_LIMIT)
    maximum, cutoff = maximum_products(primes, E_LIMIT)
    m_upper, k_lo, k_hi = product_envelopes(primes)
    h_lo = F(0)
    excluded = []
    hits = []
    for e in range(E_LIMIT+1):
        value = local(2, e)
        if e <= 5:
            assert value == (2 if e == 3 else 1)
            if value == 1:
                hits.append([e, 1, 1])
                h_lo += F(1, 2**e)
            continue
        target = 1/value
        k = v2(target.numerator)-v2(target.denominator)
        assert 1 <= k <= E_LIMIT
        if maximum[k] < target:
            excluded.append(e)
            continue
        assert maximum[k-1] <= target
        for b in small_solutions(target, k):
            hits.append([e, 1, b])
            h_lo += F(1,2**e*b)
    assert h_lo==F(519473,280896)
    w = tilted(primes)
    e_tail = m_upper*w/8
    assert e_tail < F(2,10**52)
    h_hi = h_lo + e_tail
    c_lo, c_hi = h_lo/(4*k_hi), h_hi/(4*k_lo)
    result = {
        "arithmetic": "exact integers and fractions; displayed decimals rounded outward",
        "cutoffs": {"Euler primes": PRIME_LIMIT, "binary exponent": E_LIMIT, "budget_DP_max_prime": cutoff},
        "brute_local_checks": check_local(primes),
        "entire_exponents_excluded_by_budget": excluded,
        "exact_witnesses_e_M_b": hits,
        "exact_lower_H_as_fraction": str(h_lo),
        "squarefull_harmonic_sum_upper": decimal(m_upper, True, 16),
        "tilted_upper": decimal(w,True,55),
        "H_upper_error_from_large_e_only": decimal(e_tail, True, 55),
        "K_Landau_Ramanujan": interval(k_lo, k_hi),
        "H_1": interval(h_lo, h_hi),
        "C_1": interval(c_lo, c_hi),
    }
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
