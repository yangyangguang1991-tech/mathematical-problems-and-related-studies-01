#!/usr/bin/env python3
"""Independent direct checks of three tests on Paul Underwood's PrimePages bio.
No input files, network calls, third-party modules, or reduced exponents.
"""
from math import gcd, isqrt, prod

CASES = (
    (460848109741111, (967, 62791, 7589863), 8332188707703, 444183732325709,
     (376112899120799, 98864809960684)),
    (19666547563951, (1471, 8527, 1567903), 1176392307635, 17313762948685, None),
)


def eq(label, actual, expected):
    if actual != expected:
        raise ArithmeticError(f"{label}: got {actual}, expected {expected}")
    return actual


def is_prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def jacobi(a, n):
    if n < 1 or n % 2 == 0:
        raise ValueError("positive odd denominator required")
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        if a % 4 == n % 4 == 3:
            result = -result
        a, n = n % a, a
    return result if n == 1 else 0


def symbol(a, n, primes):
    # Independently cross-check reciprocity by Euler's criterion at each factor.
    local = [pow(a, (p-1)//2, p) for p in primes]
    signs = [(-1 if v == p-1 else v) for p, v in zip(primes, local)]
    eq("Euler criterion", all(v in (-1, 0, 1) for v in signs), True)
    return eq("Jacobi cross-check", jacobi(a, n), prod(signs))


def matrix_product(n, u, v):
    a, b, c, d = u
    e, f, g, h = v
    return ((a*e+b*g) % n, (a*f+b*h) % n,
            (c*e+d*g) % n, (c*f+d*h) % n)


def check_quadratic(n, A, B, u, v, target):
    """Require (u+vL)^(n+1)=target modulo n, L^2-AL+B."""
    # Column matrix of multiplication in the ordered basis 1,L.
    base = (u % n, (-B*v) % n, v % n, (u+A*v) % n)
    res = (1, 0, 0, 1)
    exponent = n+1
    while exponent:
        if exponent & 1:
            res = matrix_product(n, res, base)
        base = matrix_product(n, base, base)
        exponent //= 2
    t = target % n
    eq("multiplication matrix", res, (t, 0, 0, t))
    return res[0], res[2]


def selfridge(n, primes, x):
    eq("N>5", n > 5, True)
    eq("coprime to 30", gcd(n, 30), 1)
    eq("Selfridge gcd", gcd(x**3-x, n), 1)
    eq("Selfridge Jacobi", symbol(x*x-4, n, primes), -1)
    values = []
    for z in (x-2, x+2):
        j = symbol(z, n, primes)
        eq("Euler sign nonzero", abs(j), 1)
        eq("Euler", pow(z, (n-1)//2, n), j % n)
        values.append(j)
    eq("Fermat", pow(x, n-1, n), 1)
    lucas = check_quadratic(n, x, 1, 0, 1, 1)
    print(f"  Selfridge x={x}: Euler/Jacobi {tuple(values)}, Fermat 1, Lucas {lucas}")


def two_parameter(n, primes, b):
    r = 1
    a = 2**r
    eq("n nonsquare", isqrt(n)**2 != n, True)
    eq("b mod n", b % n != 0, True)
    eq("first gcd", gcd(a*a-b, n), 1)
    eq("second gcd", gcd(a*a-2*b, n), 1)
    disc = a*a-4*b
    # The Kronecker symbol for our odd positive n is the Jacobi symbol.
    eq("Kronecker", symbol(disc, n, primes), -1)
    eq("Euler", pow(disc, (n-1)//2, n), n-1)
    value = check_quadratic(n, a, b, 0, 2, 4*b)
    print(f"  Two Parameter a={a}, b={b}: Kronecker/Euler -1, (2L)^(n+1) {value}")


def double_fermat_frobenius(n, primes, x, y):
    eq("coprime to 30", gcd(n, 30), 1)
    eq("separation", gcd(x*x-y*y, n), 1)
    for z in (x, y):
        eq("Double gcd", gcd(z**3-z, n), 1)
        eq("Double Jacobi", symbol(z*z-4, n, primes), -1)
        eq("Double Fermat", pow(2*z, n-1, n), 1)
        value = check_quadratic(n, z, 1, z, 1, 2*z*z+1)
        print(f"  Double parameter {z}: Fermat 1, (L+z)^(n+1) {value}")


def structural_checks(n, primes, x, b, xy):
    """Extra identities used for a separate short proof."""
    eq("square root of two", x*x % n, 2)
    eq("linked parameter", (b+2*x-4) % n, 0)
    eq("common residue", n % 8, 7)
    eq("local residues", all(p % 16 == n % 16 for p in primes), True)
    eq("Korselt", all((n-1) % (p-1) == 0 for p in primes), True)
    eq("exponents", all((n-p) % (8*(p-1)) == 0 for p in primes), True)
    eq("unit b", gcd(b, n), 1)
    if xy:
        for z in xy:
            traces = []
            for p in primes:
                eq("local irreducibility", pow(z*z-4, (p-1)//2, p), p-1)
                v = (9*z*z*pow(2*z*z+1, -1, p)-2) % p
                eq("ratio trace", v*(v*v-2) % p, 0)
                traces.append(v)
            print(f"  Double ratio traces {z}: {traces}")


def main():
    total = 0
    for n, primes, x, b, xy in CASES:
        eq("distinct primes", len(set(primes)), 3)
        eq("prime factors", all(is_prime(p) for p in primes), True)
        eq("factorization", prod(primes), n)
        print(f"n={n} = {primes[0]} * {primes[1]} * {primes[2]}")
        selfridge(n, primes, x)
        two_parameter(n, primes, b)
        total += 2
        if xy is not None:
            double_fermat_frobenius(n, primes, *xy)
            total += 1
        structural_checks(n, primes, x, b, xy)
    print(f"Verified {total} test instances on two composite moduli.")


if __name__ == "__main__":
    main()
