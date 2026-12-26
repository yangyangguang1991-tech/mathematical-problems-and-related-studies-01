"""Offline finite checks for identities in the pointwise proof; not a limit proof.

Uses Python standard-library integers and fractions for all asserted checks.
The optional logarithmic diagnostics are floating point and establish no asymptotic.
Run: python verify_hirzebruch_pointwise.py [output.json]
"""
from fractions import Fraction
from pathlib import Path
from math import isqrt, log, fsum, sqrt
import hashlib
import json
import sys


def primes_to(n):
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p::p] = b'\x00' * ((n-p*p)//p+1)
    return [p for p in range(2, n+1) if sieve[p]]


def valuation_factorial(n, p):
    value = 0
    while n:
        n //= p
        value += n
    return value


def digit_sum(n, p):
    result = 0
    while n:
        n, digit = divmod(n, p)
        result += digit
    return result


def psi(x):
    return x - x.numerator // x.denominator - Fraction(1, 2)


small_primes = primes_to(257)
sample_n = set(range(1, 1001))
for p in primes_to(97):
    for k in [2, 3]:
        sample_n.update([p**k - 1, p**k, p**k + 1])
    sample_n.update((p-1)*k for k in [1, 2, p-1, p, p+1])

counts = dict(exponent_digit_identity=0, boundary_indicator=0,
              rational_floor_identity=0, rational_phase_error=0,
              truncated_legendre=0, large_prime_characterization=0,
              exact_square_minus_one_exception=0)
for n in sorted(sample_n):
    for p in small_primes:
        s = digit_sum(n, p)
        exp = n//(p-1) - valuation_factorial(n, p)
        assert exp == s//(p-1) >= 0, (n, p, 'digit')
        counts['exponent_digit_identity'] += 1
        boundary = n//(p-1) - (n-1)//(p-1)
        assert boundary == int(n % (p-1) == 0), (n, p, 'boundary')
        counts['boundary_indicator'] += 1
        g = Fraction(n-p, p*(p-1))
        q = n//(p*p)
        eprime = (n-1)//(p-1) - n//p - q
        assert eprime == g-q+psi(Fraction(n,p))-psi(Fraction(n-1,p-1)), (n,p,'P8')
        counts['rational_floor_identity'] += 1
        assert g-Fraction(n,p*p) == Fraction(n-p*p, p*p*(p-1)), (n,p,'phase error')
        counts['rational_phase_error'] += 1
        if p**3 > n:
            assert exp == eprime+boundary, (n,p,'Legendre cutoff')
            counts['truncated_legendre'] += 1
        if p*p > n+1:
            assert exp in (0,1) and exp == int(s >= p-1), (n,p,'large prime')
            assert exp-int(s >= p) == int(s == p-1), (n,p,'threshold difference')
            if s == p-1:
                assert n % (p-1) == 0
            counts['large_prime_characterization'] += 1

for p in small_primes:
    n = p*p-1
    assert n//(p-1)-valuation_factorial(n,p) == 2
    assert digit_sum(n,p) == 2*(p-1)
    counts['exact_square_minus_one_exception'] += 1

diagnostics = []
diagnostic_primes = primes_to(1_000_001)
for n in [100, 1_000, 10_000, 100_000, 1_000_000]:
    low, high = [], []
    for p in diagnostic_primes:
        if p > n+1:
            break
        term = (n//(p-1)-valuation_factorial(n,p))*log(p)
        (low if p*p <= n else high).append(term)
    lo, hi = fsum(low), fsum(high)
    diagnostics.append(dict(n=n, D_over_sqrt_n=(lo+hi)/sqrt(n),
                            below_sqrt_part=lo/sqrt(n), above_sqrt_part=hi/sqrt(n)))

result = {'all_exact_checks_passed': True, 'sample_n_count': len(sample_n),
          'sample_prime_count': len(small_primes), 'counts': counts,
          'diagnostics': diagnostics,
          'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          'limitations': 'The analytic estimates in the paper are separate from these finite checks.'}
output = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('hirzebruch_pointwise_exact_checks.json')
output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
print(json.dumps(result, ensure_ascii=False, indent=2))
