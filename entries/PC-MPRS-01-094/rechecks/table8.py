"""Reproduce Pomerance and Wagstaff, Table 8. Python 3.11+, standard library."""
from array import array
from math import isqrt, lcm
from sys import argv

def odd_sieve(top):
    # Index i represents 2*i+1.
    b = bytearray([1]) * ((top+1)//2)
    b[0] = 0
    for p in range(3, isqrt(top)+1, 2):
        if b[p//2]:
            start = p*p//2
            b[start::p] = bytes((len(b)-1-start)//p+1)
    return b

def direct(limit):
    # Test d = 6*r by factoring d and computing D_lambda(d) from divisors.
    def prime(n):
        return n > 1 and all(n % p for p in range(2, isqrt(n)+1))
    out = set()
    for d in range(6,limit,6):
        a, f, p = d, 1, 2
        while p*p <= a:
            if a % p == 0:
                a //= p
                if a % p == 0:
                    break
                f = lcm(f, p-1)
            p += 1
        else:
            if a > 1:
                f = lcm(f, a-1)
            prod = 1
            for j in range(1, isqrt(f)+1):
                if f % j == 0:
                    for v in {j, f//j}:
                        if prime(v+1):
                            prod *= v+1
            if prod == d:
                out.add((d, prime(d+1)))
    return out

def counts(m):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    bound = 10**m
    rmax = (bound-1)//6
    h = max(1, rmax//2)
    # For q >= 5 prime, q divides D_(2i) precisely at multiples of (q-1)//2.
    # Store D_(2i)/6, with zero meaning that the bound has been exceeded.
    primes = odd_sieve(2*h+1)
    data = array('I',[1])*(h+1)
    assert data.itemsize >= 4
    for a in range(2,h+1):
        if primes[a]:
            q = 2*a+1
            cap = rmax//q
            for j in range(a,h+1,a):
                v = data[j]
                if v:
                    data[j] = v*q if v <= cap else 0
    del primes
    seen = bytearray(rmax+1)
    for v in data:
        seen[v] = 1
    del data
    seen[0] = 0
    # Sieve all 6*r+1, skipping multiples of 2 or 3.
    flags = bytearray([1])*(rmax+1)
    flags[0] = 0
    for p in range(5,isqrt(bound-1)+1):
        if p%2 == 0 or p%3 == 0:
            continue
        # Using composite p as well is harmless. Start at 6*r+1 >= p*p.
        start = ((p*p-1)+5)//6
        start += (-pow(6,-1,p)-start)%p
        if start <= rmax:
            flags[start::p] = bytes((rmax-start)//p+1)
    small = {(6*r,bool(flags[r])) for r in range(1,50000//6+1) if seen[r]}
    assert small == direct(50000)
    print('Independent check below 50000:',len(small))
    print('m prime composite')
    expected = [(10,4),(28,56),(152,361),(837,2812),(5177,22759),
                (36217,189894),(264727,1628333)]
    a = b = 0
    j = 1
    for i in range(3,m+1):
        last = (10**i-1)//6
        while True:
            j = seen.find(b'\1',j,last+1)
            if j == -1:
                j = last+1
                break
            if flags[j]:
                a += 1
            else:
                b += 1
            j += 1
        print(i,a,b)
        assert (a,b) == expected[i-3]

if __name__ == '__main__':
    if argv[1:] not in ([],['--full']):
        raise SystemExit('usage: python table8.py [--full]')
    counts(9 if argv[1:] else 6)
