"""Small independent checks for the block and period formulas."""
from itertools import product
from math import lcm


def block(x, b, k):
    while x % b == 0:
        x //= b
    return x % (b**k)


def direct(n, exponent, b, k):
    # Large powers of b are removed from n before raising it to the exponent.
    while n % b == 0:
        n //= b
    return block(n**exponent, b, k)


def reduced(n, exponent, b, k, factors):
    period = lcm(*(a for p, a in factors))
    phi = lcm(*((p - 1)*p**(a*k-1) for p, a in factors))
    threshold = k*period*max(a for p, a in factors)
    if exponent < threshold:
        return direct(n, exponent, b, k)
    small = threshold + (exponent-threshold) % (period*phi)
    while n % b == 0:
        n //= b
    n %= b**(k+1)
    return block(n**small, b, k)


def check_blocks():
    total = 0
    for b, factors in [(4, [(2, 2)]), (6, [(2, 1), (3, 1)]),
                       (12, [(2, 2), (3, 1)]), (18, [(2, 1), (3, 2)])]:
        for n, k in product(range(1, 451), (1, 2)):
            for e in (1, n, n+1, 3*n+2):
                if direct(n, e, b, k) != reduced(n, e, b, k, factors):
                    raise ArithmeticError((b, k, n, e))
                total += 1
    print("Direct comparisons for stripped blocks", total)


def period(p, a, k, poly):
    q = a*k
    size = p**q
    lam = (p-1)*p**(q-1) if p != 2 or q < 3 else 2**(q-2)
    mod = lcm(lam, a)
    def term(n):
        e = poly(n)
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return p**(v*e % a)*pow(n, e, size) % size
    values = [term(n) for n in range(1, 2*size+1)]
    if values[:size] != values[size:]:
        raise ArithmeticError((p, a, k, mod))
    for t in range(q+1):
        step = p**t
        if values[step:] == values[:-step]:
            return step
    raise ArithmeticError("no period")


def check_spectrum():
    total = 0
    for p, limit in [(2, 10), (3, 6), (5, 4), (7, 3)]:
        for q in range(1, limit+1):
            for a in range(1, q+1):
                if q % a:
                    continue
                k = q // a
                lam = (p-1)*p**(q-1) if p != 2 or q < 3 else 2**(q-2)
                mod = m = lcm(a, lam)
                while m % p == 0:
                    m //= p
                cases = [(1, lambda n: mod)]
                for t in range(2, q+1):
                    if p == 2 and t == 2 and q > 2:
                        continue
                    cases.append((p**t, lambda n, t=t: m*p**(q-t)*n))
                if (p, a, k) == (2, 4, 1):
                    cases.append((4, lambda n: n*(n-1)*(n-3)+4))
                for expected, poly in cases:
                    value = period(p, a, k, poly)
                    if value != expected:
                        raise ArithmeticError((p, a, k, expected, value))
                    total += 1
    print("Explicit least-period constructions", total)


if __name__ == "__main__":
    check_blocks()
    check_spectrum()
