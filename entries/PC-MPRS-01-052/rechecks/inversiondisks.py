"""Exact disk counts for tree inversion polynomials, using scaled integer balls."""
from math import comb
from fractions import Fraction as Q

def reliability(nmax):
    p = [[], [1]]
    for n in range(2, nmax+1):
        row = [1]+[0]*(n*(n-1)//2)
        for j in range(1, n):
            a = comb(n-1, j-1)
            for i, v in enumerate(p[j]):
                row[j*(n-j)+i] -= a*v
        p.append(row)
    for n in range(2, nmax+1):
        a = p[n][:]
        for _ in range(n-1):
            for j in range(1, len(a)):
                a[j] += a[j-1]
            assert a.pop() == 0
        yield n, a

def scale(a, r):
    d = len(a)-1
    return [c*r.numerator**i*r.denominator**(d-i) for i, c in enumerate(a)]

def count(a, r, bits):
    f, e, z = scale(a, r), 0, 0
    while len(f) > 1:
        L = max(map(abs, f))
        k = max(0, L.bit_length()-bits)
        if k:
            f = [x >> k for x in f]
            e = ((e+(1 << k)-1) >> k)+1
            L = max(map(abs, f))
        a0, ad = f[0], f[-1]
        if abs(abs(a0)-abs(ad)) <= 2*e:
            raise ArithmeticError("inconclusive modulus comparison")
        e = 4*L*e+2*e*e
        if abs(ad) > abs(a0):
            z += 1
            f = [ad*x-a0*y for x, y in zip(f[1:], reversed(f[:-1]))]
        else:
            f = [a0*x-ad*y for x, y in zip(f[:-1], reversed(f))]
    assert abs(f[0]) > e
    return z

def check_real(a, r):
    g = scale(a, -r)
    d = len(a)-1
    assert all(sum(g[j]*comb(d-j, i-j) for j in range(i+1)) > 0
               for i in range(d+1))

def majorant():
    # Common denominator 100**binom(n,2). No rounding.
    w = Q(77, 100)
    def den(n):
        return 100**(n*(n-1)//2)
    values = [0, 1]
    for n in range(2, 40):
        y = den(n)+sum(comb(n-1, j-1)*77**(j*(n-j))*den(n-j)*values[j]
                       for j in range(1, n))
        values.append(y)
        assert y < (2 if n >= 20 else 413)*den(n)
    n = 40
    assert 413*(sum(comb(n, j)*w**(j*(n-j)) for j in range(1, 4))
                + 2**(n-1)*w**(4*(n-4))) < Q(630, 1000)
    for j in range(1, 4):
        assert Q(n+1, n+1-j)*w**j < 1
    assert 2*w**4 < 1
    print("majorants through 39 and decreasing tail from 40 verified")

def main():
    nums = [515763,569254,571469,620946,633023,650812,678195,693051,
            704722,717652,728031,741155,749434,757528,766081]
    bits = 4096
    print("n left_ppm right_ppm left_count right_count")
    for n, a in reliability(19):
        if n < 4:
            continue
        if n == 19:
            assert count(a, Q(77, 100), bits) == 0
            print("19 770000 - 0 -")
            break
        l = nums[n-4]
        r = Q(l+1, 10**6)
        assert n == 4 or nums[n-5]+1 < l
        assert count(a, Q(l, 10**6), bits) == 0
        assert count(a, r, bits) == 2
        check_real(a, r)
        print(n, l, l+1, 0, 2)
    majorant()

if __name__ == "__main__":
    main()
