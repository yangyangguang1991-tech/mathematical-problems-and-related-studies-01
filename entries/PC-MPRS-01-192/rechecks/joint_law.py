"""Exact finite arithmetic for the magnetic fractional-part and support theorems."""
from fractions import Fraction
from functools import lru_cache
from math import comb, gcd, lcm


def prime_factors(value):
    if value < 1:
        raise ValueError("factorization requires a positive integer")
    candidate = 2
    factors = {}
    while candidate * candidate <= value:
        while value % candidate == 0:
            factors[candidate] = factors.get(candidate, 0) + 1
            value //= candidate
        candidate = 3 if candidate == 2 else candidate + 2
    if value > 1:
        factors[value] = 1
    return factors


def divisors(value):
    result = [1]
    for prime, exponent in prime_factors(value).items():
        result += [d * prime**j for d in result for j in range(1, exponent + 1)]
    return sorted(result)


def is_prime(value):
    return value >= 2 and prime_factors(value) == {value: 1}


@lru_cache(maxsize=2048)
def beta(prime):
    d = (prime - 1) // 4
    return pow(-1, d, prime) * pow(comb(2*d, d) % prime, 2, prime) % prime


def candidates(base):
    return [(d, 4*d+1) for d in divisors(base) if is_prime(4*d+1)]


def survives(k, prime, shift):
    if shift >= prime:
        return False
    residue = k % prime
    return residue != prime-1 and not (1 <= residue <= shift)


def local_residue(k, prime, shift):
    if not survives(k, prime, shift):
        return 0
    value = ((1 + k) * pow(beta(prime), k, prime) * ((prime+1)//2)) % prime
    for j in range(1, shift + 1):
        value = value * (j - k) % prime
    return value


def fractional_vector(n, shifts):
    if n < 1 or not shifts or min(shifts) < 0:
        raise ValueError("supply n >= 1 and a nonempty list of nonnegative shifts")
    parts = [Fraction(0) for _ in shifts]
    for d, prime in candidates(n):
        k = n // d
        for i, shift in enumerate(shifts):
            parts[i] += Fraction(local_residue(k, prime, shift), prime)
    return tuple(x % 1 for x in parts)


def support_closure(shift, primes):
    """Return the minimal divisibility requirement and all the primes it forces."""
    target = set(primes)
    if shift < 0 or any(p % 4 != 1 or p <= shift or not is_prime(p) for p in target):
        raise ValueError("each target prime must be 1 mod 4 and larger than the shift")
    base = lcm(*[(p-1)//4 for p in target], *[p for p in target if p <= shift+2])
    forced = {q for _, q in candidates(base) if q > shift and base % q == 0}
    return base, target | forced


def target_residue(x, prime):
    if x.denominator % prime:
        return 0
    return x.numerator * pow(x.denominator // prime, -1, prime) % prime


def combine_congruences(a, m, b, n):
    common = gcd(m, n)
    if (b - a) % common:
        return None
    step = n // common
    multiple = ((b - a) // common * pow(m // common, -1, step)) % step
    return (a + m * multiple) % (m * step), m * step


def residue_classes(prime, shifts, target):
    d = (prime-1) // 4
    wanted = tuple(target_residue(v, prime) for v in target)
    period = prime * (prime-1)
    for k in range(period):
        if all(local_residue(k, prime, s) == v for s, v in zip(shifts, wanted)):
            yield d*k, d*period


def admissible_branch(shifts, target):
    """Finite decision. Return a periodic branch certified to have witnesses, or None.

    All returned witnesses in the branch must additionally satisfy the prime
    avoidance conditions proved in the paper. Some large inputs require many CRT classes.
    """
    if len(shifts) != len(target) or not shifts or min(shifts) < 0:
        raise ValueError("the two nonempty lists must have the same length and nonnegative shifts")
    target = tuple(Fraction(v) % 1 for v in target)
    if len({s for s in shifts}) != len(shifts):
        if any(target[i] != target[j] for i,s in enumerate(shifts)
               for j,u in enumerate(shifts) if s == u):
            return None
    j0 = min(range(len(shifts)), key=shifts.__getitem__)
    den = target[j0].denominator
    if any(den % v.denominator for v in target):
        return None
    factors = prime_factors(den)
    if any(p % 4 != 1 or e != 1 or p <= shifts[j0] for p, e in factors.items()):
        return None
    primes = sorted(factors)
    def visit(i, a, modulus):
        if i == len(primes):
            base = gcd(a, modulus)
            for d, q in candidates(base):
                if q not in factors and modulus % q == 0 and survives(a//d, q, shifts[j0]):
                    return None
            return a, modulus, base
        for b, n in residue_classes(primes[i], shifts, target):
            combined = combine_congruences(a, modulus, b, n)
            if combined is not None:
                answer = visit(i+1, *combined)
                if answer is not None:
                    return answer
        return None
    return visit(0, 0, 1)


import math
from fractions import Fraction as F



def product_coeff(a, b, n):
    return sum((a[j]*b[n-j] for j in range(n+1)), F(0))


def ramanujan(initial_q, order):
    p, q, r = [F(0)], [F(initial_q)], [F(0)]
    for n in range(order):
        p.append((product_coeff(p,p,n)-q[n])/(12*(n+1)))
        q.append((product_coeff(p,q,n)-r[n])/(3*(n+1)))
        r.append((product_coeff(p,r,n)-product_coeff(q,q,n))/(2*(n+1)))
    return p


def log_integral(derivative, order):
    y = [F(1)]
    for n in range(order):
        y.append(product_coeff(y,derivative,n)/(n+1))
    return y


def coefficients(count):
    order = 4*count+2
    p, s = ramanujan(1,order), ramanujan(-1,order)
    g = log_integral([(a+b)/6 for a,b in zip(p,s)], order)
    j = log_integral([b-a for a,b in zip(p,s)], order)
    assert j[:3] == [1,0,F(1,12)]
    denom = [24*a for a in j[2:]]
    numerator_factor = [j[0]+1]+j[1:]
    h = []
    for n in range(4*count+1):
        rest = sum((denom[a]*h[n-a] for a in range(1,n+1)), F(0))
        h.append((product_coeff(g,numerator_factor,n)-rest)/denom[0])
    assert h[0] == 1 and all(not x for i,x in enumerate(h) if i%4)
    return [-h[4*n]*(-2304)**n/2 for n in range(1,count+1)]





def chi(p):
    for a in range(1,math.isqrt(p)+1,2):
        b = math.isqrt(p-a*a)
        if a*a+b*b == p:
            sign = 1 if (a-b-1)%4 == 0 else -1
            assert (sign*a-b-1)%4 == 0
            return (2*sign*a)%p
    raise AssertionError("split prime expected")


def check():
    laurent = coefficients(48)
    classical = [F(0),F(1,5)]
    shifts = list(range(10))
    classical_checks = 0
    for n in range(1,129):
        if n > 1:
            total = sum(classical[i]*classical[n-i] for i in range(1,n))
            classical.append(6*total/((4*n-2)*(4*n-3)-12))
        ell = math.factorial(4*n)*classical[n]
        e = ell/(2**(4*n)*(4*n-1))
        den = 2*math.prod(p for d,p in candidates(n))
        assert e.denominator == den
        assert ell.denominator == den//gcd(den,2*(4*n-1))
        v = F(1,2)
        for d,p in candidates(n):
            b = chi(p)
            assert (-1)**d*b*b%p == beta(p)
            v += F(pow(b,n//d,p),p)
            classical_checks += 1
        assert (e-v)%1 == 0
        assert (ell-(4*n-1)*e-F(1,2))%1 == 0
        if n <= len(laurent):
            y = laurent[n-1]*math.factorial(4*n)
            assert y.denominator == ell.denominator
            expect = [laurent[n-1]*math.factorial(4*n+s) % 1 for s in shifts]
            assert tuple(expect) == fractional_vector(n,shifts)
            for s,z in enumerate(expect):
                assert support_closure(s,prime_factors(z.denominator))[1] == set(prime_factors(z.denominator))
        if n == 1:
            assert (e,ell,y)==(F(1,10),F(24,5),F(56,5))
    print("Classical coefficients",128,"local phases",classical_checks)
    print("Magnetic fractional parts",len(laurent)*len(shifts))
    assert admissible_branch([0,1],[F(1,5),0]) is not None
    assert admissible_branch([0,1],[F(1,5)]*2) is None
    assert support_closure(5,[37,53]) == (117,{13,37,53})
    assert 13 in support_closure(5,[157])[1]
    assert fractional_vector(117,[5])[0].denominator == 13*37*53
    assert all(fractional_vector(n,[5])[0].denominator != 13*37*53 for n in range(1,117))
    print("Forced prime",13,"first index for 13*37*53",117)
    tested = 0
    for n in range(1,9):
        for s in (0,1,2):
            target = fractional_vector(n,[s,s+1])
            assert admissible_branch([s,s+1],target) is not None
            tested += 1
    print("Attainable consecutive pairs",tested)
    # A finite model of the sieve construction and the independent CRT choices.
    tests = pairs = 0
    for L in (1,2,3,4,6,10):
        V = lcm(4*L, *(q*(q-1) for d,q in candidates(L)))
        done = 0
        for D in range(13,5000,2):
            p = 4*L*D+1
            if gcd(D,V)>1 or not is_prime(p) or min(prime_factors(D))<11:
                continue
            if set(candidates(L*D)) != set(candidates(L)) | {(L*D,p)}:
                continue
            c = chi(p)
            if pow(c,4*L,p) == 1:
                continue
            assert beta(p) == (-1)**(L*D)*c*c%p
            assert len({pow(c,4*L*j,p) for j in range(D)}) >= min(prime_factors(D))
            for r in range(1,D):
                if gcd(r,D)>1:
                    continue
                z,mod = combine_congruences(1,V,r,D)
                for t in (1,2,p-1):
                    m,_ = combine_congruences(z,mod,t,p)
                    n = L*D*m
                    u = pow(c,m,p)
                    assert (4*n+t)%p==0
                    assert pow(beta(p),m,p)==(-1)**L*u*u%p
                    assert all((n//d-L*D//d)%(q*(q-1))==0 for d,q in candidates(L))
                    pairs += 1
            tests += 1
            done += 1
            if done == 4:
                break
        assert done == 4
    print("Selected primes",tests,"independent choices",pairs)
    bound = 100000
    d0 = [1]*(bound+1)
    d5 = [1]*(bound+1)
    occur = 0
    for d in range(1,bound+1):
        p = 4*d+1
        if not is_prime(p):
            continue
        for n in range(d,bound+1,d):
            if (n//d+1)%p:
                d0[n] *= p
            if survives(n//d,p,5):
                d5[n] *= p
                occur += 1
                assert 3*(p-1)<=2*n
    for n in range(1,bound+1):
        assert d0[n]//gcd(d0[n],math.prod(range(4*n+1,4*n+6))) == d5[n]
    print("Denominator comparisons",bound,"total split prime occurrences at offset five",occur)


if __name__ == "__main__":
    check()
