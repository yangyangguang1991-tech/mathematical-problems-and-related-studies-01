"""Exact checks on powers and digit extractions. Uses only the Python standard library."""
from fractions import Fraction
from math import gcd, lcm


def digit(n):
    while n % 10 == 0:
        n //= 10
    return n % 10


def shifted(n, k):
    return pow(digit(n), (k*n) % 4 + 1, 10)


def triple(n):
    return n**n + (n+1)**n + (n+2)**n


def filler(n):
    if n % 50 == 49:
        return 10
    if n % 10 == 9:
        return 10 - (2*((n+1)//10)) % 10
    return sum(pow(n+j, n, 10) for j in range(3)) % 10


def least_period(block):
    return next(p for p in range(1, len(block)+1)
                if all(x == block[(i+p) % len(block)] for i,x in enumerate(block)))


def periodic_value(block, base):
    value = 0
    for coefficient in block:
        value = value*base + coefficient
    return Fraction(value, base**len(block)-1)


def normalize(m):
    while m % 10 == 0:
        m //= 10
    s = m
    a = b = 0
    while s % 2 == 0:
        s //= 2
        a += 1
    while s % 5 == 0:
        s //= 5
        b += 1
    return s, a-b, m


def orbit_matrix(exponents, period):
    rows = sorted(set(normalize(m) for m in exponents))
    stripped = period
    while gcd(stripped, 10) > 1:
        stripped //= gcd(stripped, 10)
    modulus = lcm(stripped, *(s for s,_,_ in rows))
    big = period.bit_length()+max(abs(h) for _,h,_ in rows)+3
    for index,(s,h,_) in enumerate(rows):
        scale = 2**(big+max(h,0)) * 5**(big+max(-h,0))
        inverse = pow(scale,-1,modulus) if modulus > 1 else 0
        points = []
        for last in (1,3):
            w = inverse + modulus*((last-inverse)*pow(modulus,-1,10) % 10)
            points.append(scale*s*(w+10*modulus))
        n1,n3 = points
        assert (n3-n1) % period == 0
        coefficients = [(digit(n3//m) if n3 % m == 0 else 0) -
                        (digit(n1//m) if n1 % m == 0 else 0) for _,_,m in rows]
        assert coefficients[index] == 2 and all(c == 0 for c in coefficients[index+1:])
    return len(rows)


def verify():
    blocks = [[shifted(j,k)-digit(j) for j in range(1,101)] for k in range(4)]
    assert [least_period(block) for block in blocks] == [1,100,10,100]
    fill = [filler(j) for j in range(1,101)]
    for n in range(1,1601):
        s = triple(n)
        assert (s % 10 == 0) == (n % 10 == 9)
        adjust = digit((n+1)//50) if n % 50 == 49 else 0
        assert digit(s) == fill[(n-1) % 100] - adjust
        for k in range(8):
            assert shifted(n,k)-digit(n) == blocks[k%4][(n-1)%100]
            if n <= 180:
                assert shifted(n,k) == digit(n**(k*n+1))
    for base in range(2,38):
        corrections = [periodic_value(block,base) for block in blocks]
        assert corrections[0] < corrections[2] < corrections[1] < corrections[3]
    matrices = 0
    for bound in (20,70,120):
        for period in (1,2,5,10,12,100,375,1109,7350):
            orbit_matrix(range(1,bound+1),period)
            matrices += 1
    print("Exact three-power coefficients through 1600; 1440 full shifted powers.")
    print("Four least correction periods 1,100,10,100; rational order for B=2..37.")
    print(f"Verified {matrices} CRT lower-triangular matrices with diagonal 2.")


if __name__ == "__main__":
    verify()
