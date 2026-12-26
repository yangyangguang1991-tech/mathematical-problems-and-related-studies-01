"""Certify five abundancies by trial division from the odd start alone.

With no argument use the included 355-digit witness. Optionally pass an integer
or a JSON file whose ``n`` field contains the starting integer.
"""

import json
import sys
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path


DEFAULT_N = int(
    '10293131547581709359697759628284970608635434786292150485182938982676789750'
    '33543431806362785245970143275477159876764149237724451029604775575230900556'
    '45294838962915907239943076407912791373699477706106852205962787715136630133'
    '55390868277670733373386277286168100520430484153816038312293208361597788948'
    '12150113177927948238327195460649312390482561422055528109375'
)
TRIAL_LIMIT = 853


def primes_through(limit):
    sieve = bytearray(b'\x01') * (limit + 1)
    sieve[:2] = b'\x00\x00'
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p) // p + 1)
    return [p for p, present in enumerate(sieve) if present]


def divisor_ratio(p, exponent):
    power = p**exponent
    return Fraction((p * power - 1) // (p - 1), power)


def trial_enclosure(m, primes):
    known = {}
    for p in primes:
        while m % p == 0:
            m //= p
            known[p] = known.get(p, 0) + 1
    lower = prod((divisor_ratio(p, e) for p, e in known.items()), start=Fraction(1))
    cap = 0
    while m > TRIAL_LIMIT:
        m //= TRIAL_LIMIT + 1
        cap += 1
    upper = lower * Fraction(TRIAL_LIMIT + 1, TRIAL_LIMIT) ** cap
    return known, lower, upper, cap


def decimal_bound(value, upper):
    scaled = value.numerator * 10**12
    integer = ((scaled + value.denominator - 1) if upper else scaled) // value.denominator
    return f'{integer // 10**12}.{integer % 10**12:012d}'


def verify(n):
    assert n > 6 and n % 12 == 11 and gcd(n, n + 2) == 1
    primes = primes_through(TRIAL_LIMIT)
    factors = {}
    for j in (-1, 0, 1, 2, 3):
        known, lo, hi, cap = trial_enclosure(n + j, primes)
        factors[j] = known
        assert hi < 2 if j in (-1, 3) else lo > 2
        print(f'n{j:+d}: {decimal_bound(lo, False)} <= I <= {decimal_bound(hi, True)}; '
              f'residual factor count <= {cap}')

    cores = [Fraction(1), Fraction(1)]
    counts = [0, 0]
    excess = []
    for p in (p for p in primes if 5 <= p <= 853):
        e = sum(p <= b for b in (853, 37, 13, 7, 5))
        e0, e2 = factors[0].get(p, 0), factors[2].get(p, 0)
        assert not (e0 and e2) and e0 + e2 >= e
        flag = int(bool(e2))
        cores[flag] *= divisor_ratio(p, e)
        counts[flag] += 1
        if e0 + e2 > e:
            excess.append((p, 2 * flag, e0 + e2 - e))
    assert sum(counts) == 145 and all(x > 2 for x in cores)
    print(f'D6 primes in n and n+2 = {counts}; extra exponents (prime,offset,extra) = {excess}')
    for j, ratio in zip((0, 2), cores):
        print(f'D6 core in n{j:+d}: {decimal_bound(ratio, False)} <= I <= '
              f'{decimal_bound(ratio, True)}')


if __name__ == '__main__':
    if len(sys.argv) == 1:
        start = DEFAULT_N
    elif len(sys.argv) == 2:
        arg = sys.argv[1]
        start = int(arg if arg.isdecimal() else json.loads(Path(arg).read_text())['n'])
    else:
        raise SystemExit('usage: python isolated.py [integer or JSON path]')
    verify(start)
