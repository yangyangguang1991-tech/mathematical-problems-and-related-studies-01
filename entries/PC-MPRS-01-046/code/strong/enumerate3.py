"""Exact enumeration of the strong base-2 pseudoprimes divisible by 3.
No probable-prime test is used for the enumeration of the small prime factors.
Run with Python 3.10+ and the standard library. The only input is an upper bound.
"""
from math import gcd, isqrt, lcm
from collections import Counter
import sys


def odd(n):
    return n // (n & -n)


def sieve(top):
    a = bytearray(b'\x01')*(top+1)
    a[:2] = bytes(2)
    for p in range(2, isqrt(top)+1):
        if a[p]:
            a[p*p::p] = bytes((top-p*p)//p+1)
    return [p for p in range(2, top+1) if a[p]]


def factor(n, primes):
    for p in primes:
        if p*p > n:
            break
        if n % p == 0:
            e = 1
            n //= p
            while n % p == 0:
                e += 1
                n //= p
            yield p, e
    if n > 1:
        yield n, 1


def divisors(n, primes):
    ds = [1]
    for p, e in factor(n, primes):
        pool = ds[:]
        for _ in range(e):
            pool = [p*d for d in pool]
            ds.extend(pool)
    return ds


def order(p, primes):
    d = p-1
    for q, _ in factor(p-1, primes):
        while d % q == 0 and pow(2, d//q, p) == 1:
            d //= q
    return d


def strong3(n):
    # With n a multiple of 3, the only possible -1 is at the odd exponent.
    return n > 3 and n % 6 == 3 and pow(2, odd(n-1), n) == n-1


def search(limit):
    if limit < 27:
        return [], {}
    bound = isqrt(limit//3)
    primes = sieve(bound)
    basis = []
    for p in primes:
        if p <= 3 or p % 8 not in (1, 3):
            continue
        e = order(p, primes)
        if e % 4 == 2 and e % 3:
            basis.append((p, e))
    stats = Counter(basis=len(basis))
    hits = set()

    def visit(m, E, start, lo):
        stats['prefixes'] += 1
        top = limit//m
        # The unknown largest factor q has order 2d with d odd, d | m-1.
        # q must be at least lo and may equal the previous prime.
        for d in divisors(odd(m-1), primes):
            if d == 1:
                continue
            stats['orders'] += 1
            stop = min(top, (1 << d)+1) if d < top.bit_length() else top
            if stop < lo:
                continue
            mod = lcm(E, 2*d)
            # m == 1 (mod 2d) and gcd(m,E)=1 by construction.
            a = pow(m, -1, mod)
            first = lo + (a-lo) % mod
            if first > stop:
                continue
            stats['nonempty'] += 1
            stats['candidates'] += 1 + (stop-first)//mod
            for q in range(first, stop+1, mod):
                if q % 8 not in (1, 3) or q % 3 == 0:
                    continue
                stats['local_checks'] += 1
                if pow(2, d, q) != q-1:
                    continue
                n = m*q
                stats['final_checks'] += 1
                # q need not be proved prime here. A passing product is
                # already composite and the set removes duplicates.
                if strong3(n):
                    hits.add(n)
        for j in range(start, len(basis)):
            p, e = basis[j]
            if p*p > top:
                break
            L = lcm(E, e)
            if gcd(m*p, L) == 1:
                visit(m*p, L, j, p)

    visit(3, 2, 0, 5)
    return sorted(hits), dict(sorted(stats.items()))


def report(limit):
    ns, stats = search(limit)
    print("Inclusive limit", limit)
    for k, v in stats.items():
        print(k, v)
    print("A376255", len(ns), ns)
    missing = [n for n in ns if n % 8 == 3]
    print("A294912 exceptions", len(missing), missing)
    for n in missing:
        k = (n-1)//2
        checks = (pow(2, n-1, n), (2*n-1)*pow(2, k, n) % n,
                  (4*((3*n+3)//4)-2) % n,
                  (pow(2, k+1, n)+(n//4)*pow(2, k+2, n)) % n)
        val = (pow(2, k, 3*n)+1) % (3*n)
        if checks != (1, 1, 1, 1) or val == 0:
            raise ArithmeticError(n)
        print(n, checks, "remainder", val)


if __name__ == "__main__":
    report(int(sys.argv[1]) if len(sys.argv) > 1 else 10**12)
