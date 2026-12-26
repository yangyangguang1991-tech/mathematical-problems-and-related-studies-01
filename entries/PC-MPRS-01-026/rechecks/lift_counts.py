"""Prime-power lifting check against direct quadratic congruences."""
from math import prod, isqrt


def factor(n):
    f = {}
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
    if n > 1:
        f[n] = 1
    return f


def char(d, p):
    if d % p == 0:
        return 0
    if p == 2:
        return -1 if d % 8 in (3, 5) else 1
    return 1 if pow(d, (p-1)//2, p) == 1 else -1


def pair(n, m, t):
    # The two coefficients of (X+2)^(n+1), in the original basis.
    a, b = 1, 0
    for bit in bin(n+1)[2:]:
        a, b = (a*a-b*b) % m, ((2*a+t*b)*b) % m
        if bit == "1":
            a, b = (2*a-b) % m, (a+(t+2)*b) % m
    return (a-5-2*t) % m == b == 0


def residual(n, m, t):
    # Trace of the nth power for trace 4+t and norm 5+2t.
    s, d = 4+t, 5+2*t
    a, b, v = 2, s, 1
    for bit in bin(n)[2:]:
        c = (a*b-s*v) % m
        if bit == "1":
            a, b, v = c, (b*b-2*d*v) % m, (v*v*d) % m
        else:
            a, b, v = (a*a-2*v) % m, c, v*v % m
    return (a-s) % m


def formula(n, f):
    e = f.get(2, 0)
    if e > 1 or (e == 1 and n % 3 != 2):
        return 0
    size, signed = 1, (-1)**e
    for p, a in f.items():
        if p == 2:
            continue
        signs = []
        for t in range(p):
            s = char(t*t-4, p)
            if not s or not (pair(n, p, t) and pair(n, p, -t)):
                continue
            m = p
            for _ in range(1, a):
                m *= p
                t = (t+residual(n, m, t)) % m
                assert residual(n, m, t) == 0
            if pair(n, m, t) and pair(n, m, -t):
                signs.append(s**a)
        size *= len(signs)
        signed *= sum(signs)
    return (size-signed)//2


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    total = 0
    for n in range(2, 801):
        f = factor(n)
        count = sum(prod(char(t*t-4, p)**a for p, a in f.items()) == -1
                    and pair(n, n, t) and pair(n, n, -t)
                    for t in range(n))
        assert formula(n, f) == count, n
        if f == {n: 1}:
            assert count == (1 if n == 2 else (n-1)//2)
        total += count
    print("all moduli 2 through 800, total solutions", total)


if __name__ == "__main__":
    main()
