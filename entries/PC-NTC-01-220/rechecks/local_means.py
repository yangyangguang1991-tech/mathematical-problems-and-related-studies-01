"""Check the finite periodic averages, root sets and the signed divisor formula."""
from fractions import Fraction as Q
from math import log, fsum, prod, isqrt
from collections import Counter

def local(p,e):
    if p == 2:
        return Q(2**(e+1)-3, 2**e) if e else Q(1)
    return Q(p**(e+1)-1,(p-1)*p**e)

def exponent(n,p,cap):
    j = 0
    while j < cap and n % p == 0:
        n //= p
        j += 1
    return j

def test(primes,cap):
    period = prod(p**cap for p in primes)
    start = 101*102//2
    expected = 0.
    empirical = 0.
    for p in primes:
        counts = Counter(exponent(n,p,cap) for n in range(start,start+period))
        for e in range(cap+1):
            prob = Q(p-1,p**(e+1)) if e < cap else Q(1,p**cap)
            assert counts[e] == period*prob
            assert local(p,e) <= local(p,e+1) or (p==2 and e==0)
            expected += float(prob)*log(local(p,e))
        empirical += fsum(counts[e]*log(local(p,e)) for e in counts)/period
    assert abs(expected-empirical) < 1e-14
    print(primes, cap, period, format(expected,'.10f'))

def split():
    count = 0
    for p in range(3,180,2):
        if any(p % j == 0 for j in range(2,isqrt(p)+1)):
            continue
        residues = Counter((-(h*(h+1)//2)) % p for h in range(p))
        for t in range(64):
            d = (1-8*t)%p
            expected = 1 if d == 0 else 2 if pow(d,(p-1)//2,p) == 1 else 0
            assert residues[t%p] == expected
            count += 1
    print('quadratic root counts',count)

if __name__ == '__main__':
    test((2,3,5,7),2)
    test((2,3,5),3)
    test((2,3),6)
    split()
