"""Direct finite checks for the three quadratic counting formulas."""
from math import gcd, prod, isqrt
from functools import cache
from itertools import product
from collections import Counter


def chi(a, p):
    z = pow(a, (p-1)//2, p)
    return -1 if z == p-1 else z


def power(p, t, b, x, y, exponent):
    # Compute (x+yZ)^exponent for Z^2=tZ-b.
    def mul(a, c, d, e):
        return (a*d-c*e*b) % p, (a*e+c*d+t*c*e) % p
    a, c = 1, 0
    while exponent:
        if exponent & 1:
            a, c = mul(a, c, x, y)
        x, y = mul(x, y, x, y)
        exponent >>= 1
    return a, c


def trace(t, n, p):
    a, b = 2, t
    for s in bin(n)[2:]:
        if s == "1":
            a, b = (a*b-t) % p, (b*b-2) % p
        else:
            a, b = (a*a-2) % p, (a*b-t) % p
    return a


@cache
def phi(d):
    return sum(gcd(i, d) == 1 for i in range(d))


def factors(n):
    answer = []
    for p in range(2, isqrt(n)+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return []
            answer.append(p)
    if n > 1:
        answer.append(n)
    return answer


def orders(g, omit, sign=None, p=None):
    return sum(phi(i) for i in range(1, g+1) if g % i == 0
               and i not in omit
               and (sign is None or (((p+1)//2) % i == 0) == (sign == 1)))//2


def check(n, ps):
    k = len(ps)
    even = any(((n-1)//(p-1)) % 2 == 0 for p in ps)
    sums = []
    sign_counts = []
    shift_counts = Counter()
    for p in ps:
        u, v = gcd((n-p)//(p-1), p+1), gcd(n+1, p+1)
        # Scaling the first parameter by a unit.
        for a in (1, 2, p-1):
            direct = set()
            for b in range(1, p):
                if (a*a-b)*(a*a-2*b) % p == 0:
                    continue
                if pow(a*a-4*b, (n-1)//2, p) != p-1:
                    continue
                if power(p, a, b, 0, 2, n+1) == (4*b % p, 0):
                    direct.add(b)
            if a == 1:
                original = direct
            assert direct == {b*a*a % p for b in original}
        assert len(original) == (0 if ((n-1)//(p-1)) % 2 == 0 else
                                 orders(u, {1, 2, 3, 4}))
        if len(ps)>1 and gcd(n, 30) != 1:
            continue
        options = Counter()
        for x in range(2, p-1):
            if (x*x-4) % p and power(p, x, 1, 0, 1, n+1) == (1, 0):
                options[chi(x+2, p), pow(x+2, (n-1)//2, p),
                        pow(x-2, (n-1)//2, p)] += 1
        sums.append(options)
        sign_counts.append({s: orders(v, {1, 2, 3, 4, 6}, s, p) for s in (-1, 1)})
        for c in {1, 2, 3, (p-1)//2, p-1}:
            h = c*(c+1)
            got = {x for x in range(2, p-1) if (x*x-4) % p and
                   power(p, x, 1, c*x, 1, n+1) == ((1+h*x*x) % p, 0)}
            assert all(chi(x*x-4, p) == -1 for x in got)
            if (2*c+1) % p == 0:
                expected = ((p-1)//2 - (chi(-1, p) == -1)
                            - 2*(chi(-3, p) == -1)) if u % 2 == 0 else 0
                assert len(got) == expected
                shift_counts["exceptional"] += 1
                continue
            squares = set()
            for t in range(p):
                if chi(t*t-4, p) != -1 or trace(t, u, p) != 2:
                    continue
                b = (2*h+1-h*t) % p
                if b:
                    y = (t+2)*pow(b, -1, p) % p
                    if y != 1 and chi(y, p) == 1:
                        squares.add(y)
            assert len(got) == 2*len(squares)
            assert {x*x % p for x in got} == squares
            shift_counts["regular"] += 1
    if sums and len(ps) > 1:
        assert k % 2 or even
        total = 0
        for row in product(*sums):
            sign = prod(item[0] for item in row)
            if k % 2 and all(z[1] == sign % p and z[2] == -sign % p
                             for z, p in zip(row, ps)):
                total += prod(a[z] for a, z in zip(sums, row))
        expect = 0 if even else sum(prod(d[s] for d in sign_counts) for s in (-1, 1))
        assert total == expect
    return shift_counts


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    cases = []
    shifts = Counter()
    for n in range(3, 200001, 2):
        ps = factors(n)
        if len(ps) > 1 and all((n-1) % (p-1) == 0 for p in ps):
            cases.append(n)
            shifts.update(check(n, ps))
    assert 1729 in cases
    # Additional local examples where both types of trace occur.
    for p in (7, 11, 19, 31, 47, 79, 127):
        shifts.update(check(p+(p-1)*(p+1), [p]))
    print("Carmichael inputs through 200000", len(cases))
    print("quadratic local checks including seven extra prime coordinates", sorted(shifts.items()))


if __name__ == "__main__":
    main()
