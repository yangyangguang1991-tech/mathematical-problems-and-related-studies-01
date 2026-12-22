"""Exact CRT, q-product and outward-rounded Bessel-series checks, standard library."""
import json
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, gcd, isqrt

GRID = 10**65
M = 12_000
P = 300_000
SAMPLES = (0, 1, 2, 3, 5, 8, 12, 18)


def ceildiv(a, b):
    return -(-a // b)


def fixed(q):
    return (q.numerator*GRID // q.denominator, ceildiv(q.numerator*GRID, q.denominator))


def plus(a, b):
    return (a[0]+b[0], a[1]+b[1])


def minus(a):
    return (-a[1], -a[0])


def times(a, b):
    products = (a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1])
    return (min(products)//GRID, ceildiv(max(products), GRID))


def scale(a, n, d=1):
    if n < 0:
        return minus(scale(a, -n, d))
    return (a[0]*n//d, ceildiv(a[1]*n, d))


def pi_interval():
    def atan_inv(d):
        # The 64-term partial sum is a lower bound; include the next positive term.
        s = sum((Fraction((-1)**j, (2*j+1)*d**(2*j+1)) for j in range(64)), Fraction())
        return (s, s + Fraction(1, 129*d**129))
    a, b = atan_inv(5), atan_inv(239)
    return (fixed(16*a[0]-4*b[1])[0], fixed(16*a[1]-4*b[0])[1])


PI = pi_interval()


@lru_cache(maxsize=None)
def twice_cos(num, den):
    a = num % den
    a = min(a, den-a)
    negative = 4*a > den
    x = scale(PI, den-2*a if negative else 2*a, den)
    x2 = times(x, x)
    term, val = (GRID, GRID), (GRID, GRID)
    # Cosine alternating expansion: partial sum ending at even j is above,
    # at odd j below. Remaining terms decrease at the angles used here.
    for j in range(1, 43):
        term = scale(times(term, x2), 1, (2*j-1)*(2*j))
        val = plus(val, minus(term) if j % 2 else term)
    next_term = scale(times(term, x2), 1, 85*86)
    interval = val[0]-next_term[1], val[1]
    return scale(interval, -2 if negative else 2)


def kernel(x):
    # B(x)=2(cosh x-sinh(x)/x), t_1=2x^2/3, t_{j+1}/t_j=x^2/(2j(2j+3)).
    x2 = times(x, x)
    term = scale(x2, 2, 3)
    partial = term
    j = 1
    while True:
        d = 2*j*(2*j+3)
        next_term = scale(times(term, x2), 1, d)
        if 2*x2[1] < d*GRID and next_term[1] <= 2:
            return (partial[0], partial[1]+2*next_term[1])
        partial = plus(partial, next_term)
        term, j = next_term, j+1


def prime_powers(n):
    result = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            result.append((p, k))
        p = 3 if p == 2 else p+2
    if n > 1:
        result.append((n, 1))
    return result


@lru_cache(maxsize=None)
def root_minus_one(p, exponent):
    a = 2
    while pow(a, (p-1)//2, p) != p-1:
        a += 1
    r = pow(a, (p-1)//4, p)
    q = p
    for _ in range(1, exponent):
        r += q * ((-(r*r+1)//q * pow(2*r, -1, p)) % p)
        q *= p
    assert (r*r+1) % q == 0
    return r


def levels(m):
    if m == 1:
        return (), (0,)
    factors = prime_powers(m)
    if any(p % 4 != 1 for p, _ in factors):
        return (), ()
    phases, pieces = [], []
    for p, exponent in factors:
        q = p**exponent
        a = m//q
        rho = root_minus_one(p, exponent)
        k = rho*pow(2*a, -1, q) % q
        phases.append((q, k))
        crt = a*pow(a, -1, q)
        pieces.append((k*crt, -k*crt))
    reps = tuple(sorted(sum(x)%m for x in product(*pieces)))
    assert len(set(reps)) == 2**len(factors)
    assert all((4*(m//q)**2*reps[0]**2+1)%q == 0 for q,_ in phases)
    return phases, reps


def eta_coeffs(deg):
    def factor(poly, j, power, sign):
        out = poly.copy()
        for k in range(1, min(power, deg//j)+1):
            c = comb(power,k)*sign**k
            for i in range(deg+1-k*j):
                out[i+k*j] += c*poly[i]
        return out
    v = [1]+[0]*deg
    h = v.copy()
    for j in range(1,deg+1):
        v = factor(factor(v,j,4,-1),2*j,4,-1)
        h = factor(h,j,24,1)
    psi = [0]+[64*a for a in h[:deg]]
    rat = [1]+[0]*deg
    for j in range(1,deg+1):
        rat[j] = -psi[j]-sum(psi[k]*rat[j-k] for k in range(1,j+1))
    output = []
    for j in range(deg+1):
        val = sum(v[k]*rat[j-k] for k in range(j+1))
        assert val % (2*j+1) == 0
        output.append(val//(2*j+1))
    return output


def upper_euler():
    primes = bytearray([1])*(P+1)
    for p in range(2,isqrt(P)+1):
        if primes[p]:
            primes[p*p::p] = bytes((P-p*p)//p+1)
    z = GRID
    for p in range(5,P+1,4):
        if primes[p]:
            z = ceildiv(z*(p*p+1), p*p-1)
    # Sum_{j>P} 2/(j^2-1)=1/P+1/(P+1)<2/P.
    return ceildiv(z*P, P-2)


def minors():
    # Fraction-free elimination with exact divisions on the tested nonsingular blocks.
    def determinant(a):
        m = len(a)
        last = 1
        for i in range(m-1):
            pivot = a[i][i]
            assert pivot
            for j in range(i+1,m):
                for l in range(i+1,m):
                    value = a[j][l]*pivot-a[j][i]*a[i][l]
                    assert value % last == 0
                    a[j][l] = value//last
            last = pivot
        return a[-1][-1]

    a = [(-1)**j*x for j,x in enumerate(eta_coeffs(600))]
    assert all(x > 0 for x in a)
    assert all(x*z < y*y for x,y,z in zip(a,a[1:],a[2:]))
    cases = 0
    for n in (512, 513, 541):
        for k in range(1,11):
            for r,s in ((1,1),(1,3),(2,3),(3,2)):
                d = determinant([[a[n+r*i+s*j] for j in range(k)] for i in range(k)])
                assert d*(-1)**(k-1)>0
                cases += 1
    return {"signs":len(a), "adjacent":len(a)-2, "determinants":cases,
            "orders":[1,10], "first_seven":a[:7]}


def run():
    coeffs = eta_coeffs(40)
    assert coeffs[:6] == [1,-44,1126,-27096,640909,-15036548]
    examples = {m: levels(m)[1][0] for m in (65,1105,2017,160225,5**6*13*17)}
    assert [examples[m] for m in (65,1105,2017,160225)] == [7,216,894,2999]
    tallies = {n: (0,0) for n in SAMPLES}
    retained_mass = 0
    supported = 0
    for m in range(1,M+1):
        phases, reps = levels(m)
        if m<=400 and m%2:
            roots = {r for r in range(m) if (4*r*r+1)%m==0}
            frequencies = {sum(a*(m//q) for (q,_),a in zip(phases,choice))%m
                           for choice in product(*[(k,-k) for q,k in phases])} if reps else set()
            assert roots == frequencies
        if not reps:
            continue
        supported += 1
        retained_mass += len(reps)*GRID//(m*m)
        for n in SAMPLES:
            c = (GRID, GRID)
            k = n-(m-1)//2
            for q, r in phases:
                c = times(c, twice_cos(k*r % q, q))
            u = scale(PI, 2*n+1, 2*m)
            tallies[n] = plus(tallies[n], times(c,kernel(u)))
    tail_mass = upper_euler()-retained_mass
    verification = []
    for n in SAMPLES:
        a = scale(PI,2*n+1,2)
        assert a[1] < (M+1)*GRID
        # B(x) <= (2/3)x^2 cosh x and cosh(1)<2.
        tail = scale(times(times(a,a),(0,tail_mass)),4,3)[1]
        lo, hi = tallies[n]
        expect = 2*(-1)**n*coeffs[n]*GRID
        assert lo-tail <= expect <= hi+tail
        assert lo-tail > expect-GRID and hi+tail < expect+GRID
        verification.append({"n":n, "A":coeffs[n], "tail_upper_millionths":
                             ceildiv(tail*10**6,GRID), "unique_nearest_integer_recovered":True})
    assert examples[3453125] == 846
    return {"minors":minors(), "scale":GRID,"m_cutoff":M,"euler_cutoff":P,"supported_levels":supported,
            "direct_CRT_check_through":400,"eight_sign_choices_at_160225":len(levels(160225)[1])//2,
            "canonical_phases":examples,"eta_coefficients_through_40":coeffs,
            "exact_series_cross_checks":verification}


if __name__=="__main__":
    print(json.dumps(run(), indent=2))
