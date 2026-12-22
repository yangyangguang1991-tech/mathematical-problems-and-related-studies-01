"""Exact search over odd prime-power factorizations. Uses only Python's standard library."""
from bisect import bisect_left
from math import isqrt, prod


def odd_primes(limit):
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit-p*p)//p + 1)
    return [k for k in range(3, limit+1, 2) if sieve[k]]


def four_abundant_prefixes(cap, visit_multiples, exclude=None):
    """Cover every odd m<=cap with sigma(m)>=4m. A covered multiple may occur twice."""
    primes = odd_primes(100000)
    blocks = []
    visited = sufficient = 0

    def visit(i, n, sigma):
        nonlocal visited, sufficient
        visited += 1
        if sigma >= 4*n:
            sufficient += 1
            visit_multiples(n, cap//n)
            return

        tested = False
        # Indices are deliberately checked by Python. An inadequate prime table causes
        # an error before a result can be reported. No unexamined tail is truncated.
        while n*primes[i] <= cap:
            cost, numerator, denominator = n, sigma, n
            j = i
            while cost*primes[j] <= cap:
                p = primes[j]
                cost *= p
                numerator *= p
                denominator *= p-1
                j += 1
            if numerator < 4*denominator:
                break
            if not tested and exclude is not None:
                tested = True
                if exclude(n, blocks):
                    return
            p = primes[i]
            power = p
            while n*power <= cap:
                blocks.append(power)
                visit(i+1, n*power, sigma*((power*p-1)//(p-1)))
                blocks.pop()
                power *= p
            i += 1

    visit(0, 1, 1)
    return visited, sufficient


def subset_residues(basis, modulus):
    residues = [0]
    for element in basis:
        residues += [(r+element) % modulus for r in residues]
    return residues


def possible_start(n, blocks, x, gap):
    """Test 1<=a<=x with n|a(a+gap), for odd n>x and a power-of-two gap."""
    assert gap > 0 and gap & (gap-1) == 0 and n > x
    assert prod(blocks) == n
    basis = []
    for block in blocks:
        quotient = n//block
        basis.append((-gap*quotient*pow(quotient, -1, block)) % n)
    mid = len(basis)//2
    right = sorted(subset_residues(basis[mid:], n))
    for left in subset_residues(basis[:mid], n):
        # First cyclic right residue at or after the value making the sum equal 1.
        i = bisect_left(right, (1-left) % n)
        first = (left+right[i % len(right)]) % n
        if 1 <= first <= x:
            return True
    return False


def sigma_odd(n, primes):
    assert n > 0 and n % 2
    result = 1
    for p in primes:
        if p*p > n:
            return result*(n+int(n > 1))
        if n % p:
            continue
        power = 1
        while n % p == 0:
            power *= p
            n //= p
        result *= (power*p-1)//(p-1)
    if n != 1:
        raise ArithmeticError("The remaining factor needs a larger prime table.")
    return result
