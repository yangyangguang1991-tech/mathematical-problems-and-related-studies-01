"""Offline integer checks for exponent classes, quadratic congruences and sequence identities. Run with ordinary Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import gcd, isqrt, lcm, perm, prod

if not __debug__:
    raise RuntimeError("Run without -O. The mathematical checks use assertions.")


def factors(n):
    assert n > 0
    out = Counter()
    i = 2
    while i*i <= n:
        while n % i == 0:
            n //= i
            out[i] += 1
        i = 3 if i == 2 else i+2
    if n > 1:
        out[n] += 1
    return out


def phi(n):
    for p in factors(n):
        n = n//p*(p-1)
    return n


def order(a, n, multiple):
    assert pow(a, multiple, n) == 1
    d = multiple
    for p in factors(multiple):
        while d % p == 0 and pow(a, d//p, n) == 1:
            d //= p
    return d


def jac(a, ps):
    # All uses supply the distinct prime factors of a squarefree odd integer.
    def leg(p):
        u = pow(a, (p-1)//2, p)
        return -1 if u == p-1 else u
    return prod(leg(p) for p in ps)


def power(n, A, B, x, y, k):
    """Power of x+yZ with Z^2=AZ-B. Return the ordered coefficients."""
    def mul(a, b, c, d):
        return ((a*c-B*b*d) % n, (a*d+b*c+A*b*d) % n)
    r, s = 1, 0
    while k:
        if k & 1:
            r, s = mul(r, s, x, y)
        x, y = mul(x, y, x, y)
        k //= 2
    return r, s


def check_fibre(n, ps, r, h):
    y = pow(2, r, n)
    assert y == n-1 and gcd(r-1, n-1) == 2*h and jac(y, ps) == -1
    assert pow(2, n-1, n) == 1 and pow(y, (n-1)//2, n) == n-1
    assert power(n, 0, -y, 1, 1, n+1) == ((1-y) % n, 0)


def fibres():
    n = 476971
    ps = (11, 131, 331)
    assert factors(n) == Counter(ps)
    t = (n-1)//2
    d = order(2, n, n-1)//2
    assert (d, t) == (195, 238485)
    counts = Counter()
    y = 1
    for r in range(1, n):
        y = 2*y % n
        if y == n-1:
            h = gcd(r-1, n-1)//2
            check_fibre(n, ps, r, h)
            counts[2*h] += 1
    assert counts == {2: 1222, 2446: 1}
    for h in range(1, t+1):
        expected = phi(t//h)//phi(d) if t % h == 0 and gcd(h, d) == 1 else 0
        assert counts[2*h] == expected
    print("PC-MPRS-01-031", n, "full scan", n-1, "classes, gcd counts", sorted(counts.items()))
    check_fibre(3, (3,), 1, 1)
    n, H = 37870128451, 175
    ps = (619, 2267, 26987)
    assert factors(n) == Counter(ps)
    assert all(p % 8 == 3 and (n-1) % (p-1) == 0 for p in ps)
    t = (n-1)//2
    d = order(2, n, n-1)//2
    assert t % H == 0 and gcd(H, (t//H)*2*d) == 1
    assert pow(2, t//H, n) == n-1
    print("PC-MPRS-01-031", n, "H", H, "d", d)
    for h in range(1, H+1):
        if H % h:
            continue
        for r in range(d, n, 2*d):
            if gcd(r-1, n-1) == 2*h:
                check_fibre(n, ps, r, h)
                print("  h", h, "r", r, "class count", phi(t//h)//phi(d))
                break
        else:
            raise AssertionError(h)


def traces(p):
    # -1 is a nonsquare. Certify order exactly 40 by testing its prime divisors.
    assert p % 4 == 3 and (p+1) % 40 == 0
    for z in range(1, p):
        a, b = power(p, 0, 1, z, 1, (p*p-1)//40)
        if all(power(p, 0, 1, a, b, 40//q) != (1, 0) for q in (2, 5)):
            break
    assert power(p, 0, 1, a, b, 40) == (1, 0) and (a*a+b*b) % p == 1
    ts = sorted({2*power(p, 0, 1, a, b, j)[0] % p for j in range(1, 20)})
    assert len(ts) == 19 and all(pow(T*T-4, (p-1)//2, p) == p-1 for T in ts)
    return ts


def simultaneous():
    n, ps = 8725951759282759, (5639, 456679, 3388439)
    assert prod(ps) == n and all(factors(p) == {p: 1} for p in ps)
    assert all((n-1) % (p-1) == 0 and gcd(p+1, (n-p)//(p-1)) ==
               gcd(n+1, p+1) == 40 for p in ps)
    def crt(values):
        return sum(a*(n//p)*pow(n//p, -1, p) for a, p in zip(values, ps)) % n
    table = [traces(p) for p in ps]
    common = [(p, ts) for p, ts in zip(ps, table)]
    total = 0
    for sign in (1, -1):
        classes = [[x for x in ts if x not in (0, 1, p-1)
                    and jac(x+2, (p,)) == sign] for p, ts in common]
        ways = prod(map(len, classes))
        total += ways
        if ways:
            x = crt([C[0] for C in classes])
            assert gcd(x**3-x, n) == 1 and jac(x*x-4, ps) == -1
            for v in (x-2, x+2):
                assert pow(v, (n-1)//2, n) == jac(v, ps) % n
            assert pow(x, n-1, n) == 1 and power(n, x, 1, 0, 1, n+1) == (1, 0)
            print("PC-MPRS-01-044 / PC-MPRS-01-024 sign", sign, "x", x, "ways", ways)
    print("PC-MPRS-01-044 / PC-MPRS-01-024 total", total)
    a = 2
    choices = [[a*a*pow(T+2, -1, p) % p for T in ts if T not in (p-1, 0)]
               for p, ts in common]
    b = crt([C[0] for C in choices])
    D = a*a-4*b
    assert b and gcd((a*a-b)*(a*a-2*b), n) == 1 and jac(D, ps) == -1
    assert pow(D, (n-1)//2, n) == n-1 and power(n, a, b, 0, 2, n+1) == (4*b % n, 0)
    print("PC-MPRS-01-044 / PC-MPRS-01-033 a", a, "b", b, "total", prod(map(len, choices)))
    for c, expected in [(1, [9, 8, 13]), (2, [8, 9, 7]), (3, [12, 12, 7])]:
        h = c*(c+1)
        choices = []
        for p, ts in common:
            roots = []
            for T in ts:
                B = (2*h+1-h*T) % p
                if B:
                    Y = (T+2)*pow(B, -1, p) % p
                    x = pow(Y, (p+1)//4, p)
                    if Y not in (0, 1) and x*x % p == Y:
                        roots.append(min(x, p-x))
            assert len(set(roots)) == len(roots)
            choices.append(roots)
        counts = list(map(len, choices))
        assert counts == expected
        xs = [crt(values) for values in zip(*choices)]
        for x in xs:
            assert gcd(x**3-x, n) == 1 and jac(x*x-4, ps) == -1
            assert pow(2*x, n-1, n) == 1
            assert power(n, x, 1, c*x, 1, n+1) == ((1+h*x*x) % n, 0)
        assert all(gcd(x*x-y*y, n) == 1 for x, y in combinations(xs, 2))
        t = min(counts)
        print("PC-MPRS-01-044 / PC-MPRS-01-043 c", c, "local counts", counts, "max length", t)
        print("  ordered maximal tuples", prod(2**t*perm(s, t) for s in counts))
        print("  verified tuple", xs)


def four(n):
    k = (n-1)//2
    return (pow(2, n-1, n), (2*n-1)*pow(2, k, n) % n,
            (4*((3*n+3)//4)-2) % n, (pow(2, k+1, n)+(n//4)*pow(2, k+2, n)) % n)


def oeis():
    limit = 1_000_000
    prime = bytearray([1])*(limit+1)
    prime[:2] = b"\x00\x00"
    for i in range(2, isqrt(limit)+1):
        if prime[i]:
            prime[i*i::i] = bytes((limit-i*i)//i+1)
    counts = Counter()
    for n in range(3, limit+1, 2):
        k = (n-1)//2
        z = pow(2, k, n)
        member = pow(2, n-1, n) == 1 and (pow(2, (3*n-1)//2, n)-z+1) % n == 0
        assert member == (z == n-1)
        if member:
            assert n % 8 in (3, 5)
            counts["prime" if prime[n] else "composite, mod 8 = "+str(n % 8)] += 1
        if prime[n]:
            assert member == (n % 8 in (3, 5))
        good = four(n) == (1, 1, 1, 1)
        assert good == (member and n % 8 == 3)
        assert (pow(2, k, 3*n) == 3*n-1) == (good and n % 3 != 0)
    print("PC-MPRS-01-041 / PC-MPRS-01-028 every odd integer from 3 to", limit, "A175865 counts", sorted(counts.items()))
    n = 186082586691
    ps, es = (3, 131, 281, 617, 2731), (1, 65, 35, 77, 13)
    k = (n-1)//2
    assert factors(n) == Counter(ps) and lcm(*es) == 5005 and k == 5005*18589669
    for p, e in zip(ps, es):
        assert k % e == 0 and (k//e) % 2 and pow(2, e, p) == p-1
    assert pow(2, 5005, n) == n-1 == pow(2, k, n)
    assert four(n) == (1, 1, 1, 1)
    residue = (pow(2, k, 3*n)+1) % (3*n)
    assert residue == 2*n == 372165173382 and k % 6 == 1
    print("PC-MPRS-01-028", n, "A294912 residues", four(n), "modulo 3N", residue)


if __name__ == "__main__":
    fibres()
    simultaneous()
    oeis()
    print("All finite checks passed.")
