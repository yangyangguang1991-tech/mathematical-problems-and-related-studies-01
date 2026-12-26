"""Finite HRR kernels, rational enclosures of Rademacher sums, and radial checks."""
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, sqrt, pi, sin, cos, exp, fsum, log
import cmath
import json
from verify_arithmetic import product_coefficients


SCALE = 10**24


class Interval:
    """Closed real interval with endpoints in 10^-24 times the integers."""
    def __init__(self, low, high):
        self.low, self.high = low, high

    def __add__(self, other):
        return Interval(self.low+other.low, self.high+other.high)

    def __mul__(self, other):
        values = [x*y for x in (self.low, self.high) for y in (other.low, other.high)]
        return Interval(min(values)//SCALE, -((-max(values))//SCALE))

    def scale(self, p, q=1):
        assert q > 0
        a, b = sorted((self.low*p, self.high*p))
        return Interval(a//q, -((-b)//q))


ZERO = Interval(0, 0)
ONE = Interval(SCALE, SCALE)


def atan_bounds(q, terms):
    partial = sum((Fraction((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(terms)),
                  Fraction(0))
    next_term = Fraction((-1)**terms, (2*terms+1)*q**(2*terms+1))
    return sorted((partial, partial+next_term))


def pi_bounds():
    a, b = atan_bounds(5, 26), atan_bounds(239, 9)
    lower, upper = 16*a[0]-4*b[1], 16*a[1]-4*b[0]
    return Interval((lower*SCALE).__floor__(), (upper*SCALE).__ceil__())


PI = pi_bounds()


def sqrt_rational(p, q):
    floor = isqrt(p*SCALE*SCALE//q)
    return Interval(floor, floor if q*floor*floor == p*SCALE*SCALE else floor+1)


@lru_cache(maxsize=None)
def cosine_quadrant(r):
    angle = PI.scale(r.numerator, r.denominator)
    square = angle*angle
    term = total = ONE
    for j in range(1, 19):
        term = (term*square).scale(1,(2*j-1)*(2*j))
        total = total+term.scale((-1)**j)
    remainder = (term*square).scale(1,37*38)
    return Interval(total.low-remainder.high, total.high)


def cosine_pi(r):
    r %= 2
    r = min(r, 2-r)
    if r > Fraction(1,2):
        return cosine_quadrant(1-r).scale(-1)
    return cosine_quadrant(r)


@lru_cache(maxsize=None)
def dedekind(h,k):
    numerator = sum((2*r-k)*(2*((h*r)%k)-k) for r in range(1,k))
    return Fraction(numerator, 4*k*k)


def kloosterman_real(m,k):
    return sum((cosine_pi(dedekind(h,k)-Fraction(2*m*h,k))
                for h in range(k) if gcd(h,k)==1), ZERO)


def bessel_factor(z2):
    # cosh(z)-sinh(z)/z, evaluated as a positive series in z².
    term, total = ONE, ZERO
    for j in range(1,49):
        term = (term*z2).scale(1,2*j*(2*j+1))
        total = total+term.scale(2*j)
    first_omitted = (term*z2).scale(1,99)
    # Ratio U_(j+1)/U_j = z²/(2j(2j+3)) for U_j=2j z^(2j)/(2j+1)!.
    assert 2*z2.high < SCALE*98*101
    return Interval(total.low, total.high+2*first_omitted.high)


def rademacher_partial(m, cutoff):
    D = 24*m-1
    z2 = (PI*PI).scale(D,36)
    total = ZERO
    for k in range(1,cutoff+1):
        term = sqrt_rational(3,k).scale(4,D) * kloosterman_real(m,k)
        total = total + term*bessel_factor(z2.scale(1,k*k))
    return total


def partition_numbers(n):
    row = [1]+[0]*n
    for j in range(1,n+1):
        for i in range(j,n+1):
            row[i] += row[i-j]
    return row


def kernel(c, n):
    distinct = [1]+[0]*n
    for part in range(1,n+1):
        for i in range(n,part-1,-1):
            distinct[i] += c*distinct[i-part]
    pentagonal = [(j*(3*j-1)//2, -1 if j%2 else 1)
                  for j in range(-isqrt(n)-1,isqrt(n)+2) if j*(3*j-1)//2<=n]
    return [sum(sign*distinct[i-g] for g,sign in pentagonal if g<=i)
            for i in range(n+1)]


def radial_checks():
    errors = {"odd": [], "even": []}
    exact_zeros = 0
    for c in (2,3):
        a = log(c)
        for k in range(1,13):
            for h in range(k):
                if gcd(h,k)!=1:
                    continue
                phase = [cmath.exp(2j*pi*((h*j)%k)/k) for j in range(k)]
                even = k%2==0
                small = (1 if even else -1)*c**(-k)
                dilog = fsum(small**j/(j*j) for j in range(1,110))
                A = a*a/2+(dilog+(-pi*pi/6 if even else pi*pi/12))/k**2
                logC = sum((.5-j/k)*(cmath.log(1+c*phase[j%k])-cmath.log(1+phase[j%k]))
                           for j in range(1,k+1) if not even or j!=k//2)
                C = cmath.exp(logC)*(sqrt(2) if even else 1)
                assert abs(abs(C)-(2 if even else sqrt(2))/sqrt(1+c)) < 1e-12
                # Grid chosen away from the exact cosine zeros.
                for steps in (3,7):
                    t = a/(k*(steps+.23))
                    original = 0j
                    for j in range(1,int(40/t)+1):
                        z = phase[j%k]*exp(-t*j)
                        original += cmath.log(1+c*z)-cmath.log(1+z)
                    oscillation = cos(pi*a/(k*t)) if even else 1
                    ratio = cmath.exp(original-A/t)/(C*oscillation)
                    relative = abs(ratio-1)
                    assert relative < .08
                    errors["even" if even else "odd"].append(relative)
                if even:
                    for r in range(8):
                        j = k*(2*r+1)//2
                        assert (h*j)%k==k//2 and 2*j==k*(2*r+1)
                        exact_zeros += 1
    return {key: {"n":len(values), "max_relative_error":format(max(values),".4g")}
            for key,values in errors.items()}, exact_zeros


def certify():
    n = 120
    p = partition_numbers(n)
    for c in (-2,0,1,2,3,5,Fraction(3,2)):
        K = kernel(c,n)
        row = product_coefficients(c,n)
        assert row == [sum(K[i-2*m]*p[m] for m in range(i//2+1)) for i in range(n+1)]
    # With K=64 and m<=32, x_m/(K+1)<1/2 and 2 pi²/(9 sqrt(3))<4/3.
    # exp(1/2)<2, hence the infinite-tail bound is < 1/3.
    max_gap = max_width = 0
    for m in range(1,33):
        result = rademacher_partial(m,64)
        gap = max(abs(result.low-p[m]*SCALE), abs(result.high-p[m]*SCALE))
        assert 6*gap < SCALE
        max_gap, max_width = max(max_gap,gap), max(max_width,result.high-result.low)
    radial, zeros = radial_checks()
    return dict(kernel_through=n, weights=["-2","0","1","2","3","5","3/2"],
                certified_HRR_partition_values=32, exact_modulus_cutoff=64,
                analytic_tail_bound="1/3", interval_denominator=SCALE,
                max_interval_width_numerator=max_width,
                max_partial_gap_to_integer_numerator=max_gap,
                floating_radial_diagnostics=radial, exact_zero_index_checks=zeros)


if __name__=="__main__":
    print(json.dumps(certify(),indent=2))
