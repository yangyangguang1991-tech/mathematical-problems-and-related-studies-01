"""Exact finite part of entry 088 and cross-checks of entry 224.
Python 3.11 or later. No third-party dependencies.
"""
from itertools import product
from math import factorial, isqrt, lcm, prod


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def capacity(t):
    return prod(p**(t//(p-1)) for p in primes(t+1))


def valuation(n,p):
    m = 0
    while n:
        n //= p
        m += n
    return m


def digits(n,p):
    s = 0
    while n:
        n,d = divmod(n,p)
        s += d
    return s


def finite_inequalities():
    for k in range(12,48,2):
        L = lcm(*range(1,k+2))
        assert (k+2)**2 * capacity(k) >= 4*L*L
    for t in range(14,256,2):
        assert t*capacity(t) <= (2<<t)*capacity(t-2)
    assert factorial(48) >= 16**49
    print('Exact overlap and capacity checks:', 18,121)


def small_records():
    # Full sieve, independently of the T cutoff.
    N = 2**18
    smallest = [0]*N
    for p in range(2,N):
        if smallest[p] == 0:
            for k in range(p,N,p):
                if smallest[k] == 0:
                    smallest[k] = p
    best = 0
    odd = []
    for n in range(2,N):
        x = m = n
        while x > 1:
            p = smallest[x]
            e = 0
            while x%p == 0:
                e += 1
                x //= p
            m = min(m,valuation(n,p)//e)
        if m > best:
            if n%2:
                odd.append((n,best,m-1))
            best = m
    assert odd == [(45,9,9)]
    print('Odd records below 2^18, with first and last indices:',odd)


def bounded_records():
    P = primes(13)
    rows = []
    H = capacity(12)
    for powers in product(*(range(1+12//(p-1)) for p in P)):
        n = prod(p**e for p,e in zip(P,powers))
        if n == 1:
            continue
        v = [(p,e) for p,e in zip(P,powers) if e]
        m = min(valuation(n,p)//e for p,e in v)
        assert m == min((n-digits(n,p))//((p-1)*e) for p,e in v)
        rows.append((n,m))
    assert len(rows) == 4367
    # Different enumeration via complementary pairs.
    divisors = {x for d in range(1,isqrt(H)+1) if H%d==0 for x in (d,H//d)}
    assert {n for n,m in rows} == divisors-{1}
    best = where = 0
    out = []
    for n,m in sorted(rows):
        if m > best:
            if n%2:
                assert (n-1)//13 <= best
                out.append((n,best,m-1,where))
            best,where = m,n
    assert out == [(45,9,9,40),(212837625,17690396,17736465,212284800),
                   (638512875,52835324,53209402,634023936)]
    print('Odd records dividing H_12, first and last indices, preceding maximizer:')
    for line in out:
        print(*line)


def decompositions():
    # Check the pointwise and summed exponent identities on the same grid.
    P = primes(601)
    for p in P:
        total = 0
        for n in range(1,601):
            e = n//(p-1)-valuation(n,p)
            assert e == digits(n,p)//(p-1)
            total += e
            if p**3 > n:
                # Substitute the two fractional parts with common denominator.
                assert p*(p-1)*(e+n//(p*p)) == n+(p-1)*(n%p)-p*(n%(p-1))
            if p*p > n:
                assert e == sum(n//j+1 == p for j in range(n//p+1,n//(p-1)+1))
        def S(d):
            q = 600//d
            return q*601-d*q*(q+1)//2
        assert total == S(p-1)-sum(S(p**j) for j in range(1,11))
    assert capacity(4) == 720 and capacity(4)//factorial(4) == 30
    assert prod(p for p in primes(5) if p*p>5 and digits(4,p)>=p-1) == 15
    print('Prime and integer pairs:',len(P)*600)
    print('Witness at four: 720, 30, 15')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    finite_inequalities()
    small_records()
    bounded_records()
    decompositions()
