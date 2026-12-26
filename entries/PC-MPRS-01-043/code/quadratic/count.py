"""Enumerate all admissible residues at the common three-prime example.

The local counts for v_p=u_p=8 follow from the included quadratic congruence proofs.
All arithmetic uses Python integers. No inputs, files or network needed.
"""
from itertools import product, permutations
from math import gcd, isqrt, prod

P = (967, 62791, 7589863)
N = prod(P)
assert N == 460848109741111 and gcd(N, 30) == 1
assert len(set(P)) == len(P) == 3
assert all(p > 2 and all(p % j for j in range(2, isqrt(p) + 1)) for p in P)
assert all(p % 16 == 7 and (N-1) % (p-1) == 0 for p in P)


def power(a, b, e, t, d):
    """(a+bL)^e, where L^2=tL-d, modulo N."""
    def mul(z, w):
        x, y = z
        u, v = w
        return (x*u-d*y*v) % N, (x*v+y*u+t*y*v) % N
    acc, z = (1, 0), (a, b)
    while e:
        if e & 1:
            acc = mul(acc, z)
        z = mul(z, z)
        e //= 2
    return acc


def char(a, p):
    v = pow(a, (p-1)//2, p)
    return -1 if v == p-1 else v


def jac(a):
    return prod(char(a, p) for p in P)


def roots(a, p):
    if char(a, p) != 1:
        return ()
    x = pow(a, (p+1)//4, p)
    assert x*x % p == a % p
    return tuple(sorted((x, p-x)))


def combine(fibres):
    weights = [(N//p)*pow(N//p, -1, p) for p in P]
    values = {sum(x*w for x, w in zip(xs, weights)) % N for xs in product(*fibres)}
    assert len(values) == prod(map(len, fibres))
    return sorted(values)


def admissible(x):
    assert gcd(x**3-x, N) == 1 and jac(x*x-4) == -1


def main():
    first, second, third = [], [], []
    for p in P:
        v, u = gcd(N+1, p+1), gcd((N-p)//(p-1), p+1)
        assert v == u == 8
        # Traces of exact order eight solve T^2=2. Order four gives T=0.
        sqrt2 = roots(2, p)
        assert len(sqrt2) == 2
        first.append(sqrt2)
        second.append(tuple(sorted(4*pow(2+t, -1, p) % p for t in sqrt2)))
        row = {}
        for t in (0, *sqrt2):
            if (5-2*t) % p == 0:
                continue
            y = (2+t)*pow(5-2*t, -1, p) % p
            if y not in (0, 1) and roots(y, p):
                row[t] = roots(y, p)
        assert len(row) == 2
        third.append([x for pair in row.values() for x in pair])
        print("p", p, "v", v, "u", u, "sqrt2", sqrt2, "b", second[-1], "trace to roots", row)

    xs, bs, zs = map(combine, (first, second, third))
    for x in xs:
        admissible(x)
        for a in (x-2, x+2):
            assert pow(a, (N-1)//2, N) == jac(a) % N
        assert pow(x, N-1, N) == 1
        assert power(0, 1, N+1, x, 1) == (1, 0)
    for b in bs:
        assert b and gcd(4-b, N) == gcd(4-2*b, N) == 1
        assert jac(4-4*b) == -1 and pow(4-4*b, (N-1)//2, N) == N-1
        assert power(0, 2, N+1, 2, b) == (4*b % N, 0)
    for z in zs:
        admissible(z)
        assert pow(2*z, N-1, N) == 1
        assert power(z, 1, N+1, z, 1) == ((2*z*z+1) % N, 0)
    pairs = [(x, y) for x, y in permutations(zs, 2) if gcd(x*x-y*y, N) == 1]
    assert (len(xs), len(bs), len(zs), len(pairs)) == (8, 8, 64, 512)
    assert 8332188707703 in xs and 444183732325709 in bs
    assert (376112899120799, 98864809960684) in pairs
    print("PC-MPRS-01-024", len(xs), "traces", xs)
    print("PC-MPRS-01-033", len(bs), "values of b at a=2", bs)
    print("PC-MPRS-01-043", len(zs), "single parameters and", len(pairs), "ordered separated pairs")
    print("Lexicographically first ordered pair", pairs[0])
    print("All exact substitutions passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run Python without -O to enable checks.")
    main()
