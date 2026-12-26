"""Certified eventual ranking of exact modular-hyperbola ratios. Python 3 stdlib."""
from bisect import bisect_right
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
import json

SCALE = 10**18
PRIME_LIMIT = 500
BASE_LIMIT = 100_000
CORE_LIMIT = 30_000_000
PRODUCT_LIMIT = 20_000


def ceiling(num, den):
    return -(-num // den)


def primes_through(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            count = (limit - p*p) // p + 1
            sieve[p*p::p] = bytes(count)
    return [p for p in range(3, limit + 1, 4) if sieve[p]]


def multiply(x, y):
    a = x[0] * y[0]
    b = x[1] * y[1]
    d = gcd(a, b)
    return (a // d, b // d)


def local(p, e):
    if e == 0 or p % 4 == 1:
        return (1, 1)
    if p == 2:
        plus = (1, 1, 1, 2, 2)[e] if e <= 4 else (2**(e-4) + (-1)**(e-1)) // 3 + 3
        minus = 2**max(0, e-3)
    else:
        plus = (p-3) * p**(e-1) // 2 + 2
        for j in range(1, (e-1)//2 + 1):
            plus += (p-1) * p**(e-2*j-1)
        minus = p**(e-1) * (p-1) // 2
    return multiply((plus, minus), (1, 1))


def squarefree_parts(primes, limit):
    parts = []
    def extend(b, start, ratio):
        parts.append((b, ratio))
        for j in range(start, len(primes)):
            p = primes[j]
            if b*p > limit:
                break
            extend(b*p, j+1, multiply(ratio, (p+1, p-1)))
    extend(1, 0, (1, 1))
    return sorted(parts)


def bases(primes, limit):
    result = []
    def extend(m, start, ratio):
        a, e = m, 0
        while a <= limit:
            result.append((a, m, multiply(ratio, local(2, e))))
            a *= 2
            e += 1
        for j in range(start, len(primes)):
            p = primes[j]
            power, exponent = p*p, 2
            if m*power > limit:
                break
            while m*power <= limit:
                extend(m*power, j+1, multiply(ratio, local(p, exponent)))
                power *= p
                exponent += 1
    extend(1, 0, (1, 1))
    return sorted(result)


def audit_local():
    for n in range(1, 401):
        units = [x for x in range(n) if gcd(x, n) == 1]
        sums, diffs = set(), set()
        for x in units:
            inv = pow(x, -1, n)
            sums.add((x+inv) % n)
            diffs.add((x-inv) % n)
        m, target = n, (1, 1)
        for p in range(2, n+1):
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            if e:
                target = multiply(target, local(p, e))
            if m == 1:
                break
        assert Fraction(*target) == Fraction(len(sums), len(diffs))


def run():
    audit_local()
    primes = primes_through(PRODUCT_LIMIT)
    allowed = [p for p in primes if p <= PRIME_LIMIT]
    parts = squarefree_parts(allowed, CORE_LIMIT)
    fixed = bases(primes, BASE_LIMIT)
    values = [b for b, _ in parts]
    prefix_lo = [0]
    for b in values:
        prefix_lo.append(prefix_lo[-1] + SCALE // b)
    upper_k = SCALE
    for p in allowed:
        upper_k = ceiling(upper_k * (p+1), p)
    upper_u = SCALE
    for p in primes:
        den = p*(p-1)
        upper_u = ceiling(upper_u * (den+1), den)
    # Above PRODUCT_LIMIT, sum 1/(p*(p-1)) <= 1/PRODUCT_LIMIT.
    upper_u = ceiling(upper_u * PRODUCT_LIMIT, PRODUCT_LIMIT-1)
    z_lo = sum(SCALE // a for a, _, _ in fixed)
    z_hi = sum(ceiling(SCALE, a) for a, _, _ in fixed)
    beta = ceiling(4*upper_k, 3*(PRIME_LIMIT-1))
    prefix_error, retained = 0, 0
    masses = defaultdict(int)
    for a, m, ratio_a in fixed:
        cutoff = bisect_right(values, CORE_LIMIT // a)
        prefix_error += ceiling(upper_k-prefix_lo[cutoff], a)
        for j in range(cutoff):
            b, ratio_b = parts[j]
            if gcd(m, b) == 1:
                t = multiply(ratio_a, ratio_b)
                masses[t] += SCALE // (a*b)
                retained += 1
    errors = {
        "omitted_bases": 2*upper_u-z_lo,
        "omitted_large_single_prime": ceiling(z_hi*beta, SCALE),
        "omitted_smooth_large_product": prefix_error,
        "all_rounding_of_retained_terms": retained,
    }
    universal_error = sum(errors.values())
    ordered = sorted(masses.items(), key=lambda item: (-item[1], item[0]))
    verified = []
    for j in range(len(ordered)-1):
        t, weight = ordered[j]
        next_weight = ordered[j+1][1]
        if weight <= next_weight + universal_error:
            break
        verified.append({
            "level": str(Fraction(*t)),
            "H_lower_units": weight,
            "next_and_all_others_H_upper_units": next_weight + universal_error,
            "gap_lower_units": weight - next_weight - universal_error,
        })
    assert [v["level"] for v in verified[:5]] == ["1", "2", "4/3", "2/3", "6/5"]
    assert universal_error < 34*SCALE//1000
    return {
        "scale": SCALE, "bounds_integer_units_one_over_scale": True,
        "limits": {"base": BASE_LIMIT, "prime": PRIME_LIMIT,
                   "core": CORE_LIMIT, "squarefull_euler_product": PRODUCT_LIMIT},
        "local_verified_against_definition_through": 400,
        "squarefree_parts": len(parts), "bases": len(fixed),
        "retained_cores": retained, "retained_levels": len(masses),
        "K_P_upper_units": upper_k, "U_upper_units": upper_u,
        "Z_A_lower_units": z_lo, "Z_A_upper_units": z_hi, "beta_P_upper_units": beta,
        "omitted_error_upper_units": errors, "total_error_upper_units": universal_error,
        "finite_six_leaders": [{"t": str(Fraction(*t)), "floor_mass_units": h}
                               for t, h in ordered[:6]],
        "certified_eventual_ranks": verified,
    }


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=True, indent=2))

