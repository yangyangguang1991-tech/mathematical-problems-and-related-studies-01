"""Exact verification of Oller--Grau (2011) Conjecture 26 counterexample.

Standard Python only. No floating-point computations or third-party libraries.
Run next to oller_grau26_base11_certificate.txt. Use --generate-certificate
to reproduce that certificate before checking it.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import sys

B, K, P = 2310, 2309, 11
PRIMES = (2, 3, 5, 7, 11)
ALPHABET = '0123456789A'
CERTIFICATE = Path(__file__).with_name('oller_grau26_base11_certificate.txt')


def vp_factorial(n, p):
    total = 0
    while n:
        n //= p
        total += n
    return total


def digit_count(n, base):
    assert n > 0
    count = 0
    while n:
        n //= base
        count += 1
    return count


def main():
    assert B == 2 * 3 * 5 * 7 * 11 and K == B - 1
    m = (B // P) ** K
    if '--generate-certificate' in sys.argv:
        digits, q = [], m
        while q:
            q, d = divmod(q, P)
            digits.append(ALPHABET[d])
        s = ''.join(reversed(digits))
        CERTIFICATE.write_text('\n'.join(s[i:i+80] for i in range(0, len(s), 80)) + '\n', encoding='ascii')
    symbols = ''.join(CERTIFICATE.read_text(encoding='ascii').split())
    assert symbols and symbols[0] != '0'
    rebuilt = digit_sum = 0
    digits = []
    for ch in symbols:
        d = ALPHABET.index(ch)
        assert 0 <= d < P
        rebuilt = P * rebuilt + d
        digit_sum += d
        digits.append(d)
    assert rebuilt == m
    assert len(symbols) == 5149 and digit_sum == 25700
    n = B ** K
    assert n == P ** K * m and n % 10 == 0
    vals = {p: vp_factorial(n, p) for p in PRIMES}
    z = min(vals.values())
    assert z == vals[11] == (n - digit_sum) // 10
    assert all(vals[p] > z for p in PRIMES if p != 11)
    truncation = n // 10 - 1
    alpha = truncation - z
    assert alpha == 2569 == B + 259
    eta, claimed_bound = digit_count(alpha, B), digit_count(K, B)
    assert eta == 2 and claimed_bound == 1 and eta > claimed_bound
    result = {
        'b': B, 'k': K, 'digit_sum': digit_sum,
        'certificate_digits': len(symbols),
        'digit_histogram_0_through_10': [Counter(digits)[i] for i in range(P)],
        'certificate_sha256': sha256(CERTIFICATE.read_bytes()).hexdigest(),
        'alpha_article_convention': alpha, 'alpha_ordinary_floor': alpha + 1,
        'eta': eta, 'conjectured_upper_bound': claimed_bound,
        'direct_legendre_minimizer': 11,
        'status': 'EXACT_COUNTEREXAMPLE_VERIFIED',
        'claim_scope': 'Counterexample to the printed statement of Conjecture 26'
    }
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
