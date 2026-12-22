"""Independent finite-difference and recurrence checks for arithmetic power sums."""
from math import gcd, lcm, prod


def primes(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def val(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def translate(n, h, k):
    if not h or not k:
        return n
    g = 1
    for p in primes(n):
        a = e = val(n, p)
        if h % p == 0:
            e += int(p == 2 and h % 4 == 2 and k >= 3 and k % 2 == 1)
        elif p == 2:
            e -= int(a == 1 or k == 1 or k % 2 == 0)
        elif k % (p-1) == 0:
            e -= 1
        else:
            e += val(k, p)
        g *= p**e
    return g


def reduced(n):
    return n // prod(primes(n))


def main():
    translations = exponents = centered = 0
    for n in range(1, 37):
        odd_test = 1 + 2*n*lcm(*(p-1 for p in primes(n)))
        even_test = lcm(2, *(p-1 for p in primes(n*(n*n-1))))
        for h in range(-8, 10):
            for k in range(25):
                def F(u):
                    return sum((u+i*h)**k for i in range(n))
                fixed = gcd(*(F(u) for u in range(1, k+2)))
                assert fixed == translate(n, h, k)
                assert fixed == gcd(F(0), F(h), F(1), F(1+h))
                translations += 1
            for u in range(-15, 16):
                v = [u+i*h for i in range(n)]
                seq = v.copy()
                s = sum(v)
                g = odd = 0
                # Each sequence is a sum of n geometric progressions.
                # Its first n terms determine its full gcd by a monic recurrence.
                for k in range(1, 2*n+1):
                    if k <= n:
                        g = gcd(g, sum(seq))
                    if k % 2:
                        odd = gcd(odd, sum(seq))
                    seq = [x*y for x, y in zip(seq, v)]
                bad = prod(p for p in primes(n) if p > 2 and h % p and (2*u+(n-1)*h) % p == 0)
                assert odd == abs(s)//bad
                if s:
                    assert odd == gcd(s, sum(pow(x, odd_test, abs(s)) for x in v))
                else:
                    assert odd == 0
                if n == 1 or h == 0:
                    assert g == abs(s)
                else:
                    t = gcd(s, sum(x*x for x in v))
                    assert t > 0
                    assert g == gcd(t, sum(pow(x, even_test, t) for x in v))
                    unit = reduced(n)*gcd(u, reduced(n-1))*gcd(u-h, reduced(n+1))
                    nonunit = 1
                    for p in primes(abs(h)):
                        nonunit *= p**val(t, p)
                        unit //= p**val(unit, p)
                    assert g == unit*nonunit
                exponents += 1
    for p in (3, 5, 7, 11, 13, 17, 19, 23):
        for s in (1, 2, p, p*p):
            for j in (0, 1, p-1):
                y = (p-1)//2 + j*p
                n = s*p
                c = s*(2*y+n+1)//2
                for m in (0, 1, 2, p-1, p, 2*p-1, 2*p+1):
                    e = m-(m % 2)
                    r = sum(pow(b, e, p*p) for b in range(-(p//2), p//2+1))
                    expected = (s if m % 2 == 0 else m*c)*r
                    actual = sum(pow(y+b, m, p*p) for b in range(1, n+1))
                    assert (expected-actual) % (p*p) == 0
                    centered += 1
    print("translation gcds", translations)
    print("full and odd exponent gcds", exponents)
    print("centered residue checks", centered)


if __name__ == "__main__":
    main()
