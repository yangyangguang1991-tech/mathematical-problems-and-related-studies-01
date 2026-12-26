"""Integer certificate for an infinite family of excluded last letters.

Run with Python 3 from any directory. A word in the explanatory output acts
from right to left. Powers of R0 have arbitrary nonnegative exponents.
"""
from fractions import Fraction
from math import comb, gcd, isqrt

from square_bound import MAPS


TARGETS = (Fraction(1), Fraction(-1), Fraction(-11, 5))
PERIOD = 2520
PRIMES = (7, 13, 19, 29, 31, 37, 41, 43, 61, 71, 73, 127, 137, 181,
          239, 241, 271, 631, 1933, 7841)


def evaluate(poly, x):
    value = 0
    for c in reversed(poly):
        value = value*x+c
    return value


def translate(poly, a, b):
    """Coefficients of poly(a+b*T), in ascending degree order."""
    return [sum(c*comb(k, j)*a**(k-j)*b**j for k, c in enumerate(poly) if k >= j)
            for j in range(len(poly))]


def normalized_pairs(num, den):
    """Return v2(value) and normalized unit modulo 8 for all T in Z_2.

    Both primitive polynomials are odd on every residue of the chart. Eight
    representatives suffice because only their residues modulo 8 enter.
    """
    def normalize(poly):
        common = gcd(*poly)
        v = (common & -common).bit_length()-1
        return [c >> v for c in poly], v
    n, nv = normalize(num)
    d, dv = normalize(den)
    out = []
    for t in range(8):
        a, b = evaluate(n, t), evaluate(d, t)
        assert a % 2 and b % 2
        out.append((nv-dv, a*pow(b, -1, 8) % 8))
    return out


def two_adic_charts():
    n1, d1 = MAPS[1]
    n2, d2 = MAPS[2]
    even = lambda f: translate(f, 0, 2)
    # At x=2t, R1 has valuation -2 and normalized unit 1, R2 valuation 1 and unit 1.
    assert set(normalized_pairs(even(n1), even(d1))) == {(-2, 1)}
    assert set(normalized_pairs(even(n2), even(d2))) == {(1, 1)}
    # At 1/x=2t, the first rational function below is x^(-2)*R1(x).
    assert set(normalized_pairs(even(n1[::-1]), even(d1[::-1]))) == {(-2, 5)}
    assert set(normalized_pairs(even(n2[::-1]), even(d2[::-1]))) == {(1, 5)}
    expected = {
        1: ({(0, 3)}, {(1, 5)}),
        3: ({(-1, 3), (-1, 7)}, {(0, 1), (0, 5)}),
        5: ({(0, 7)}, {(1, 1)}),
        7: ({(-1, 3), (-1, 7)}, {(-1, 1), (-1, 7)}),
    }
    for a, pair in expected.items():
        for i, wanted in enumerate(pair, 1):
            n, d = MAPS[i]
            out = normalized_pairs(translate(n, a, 8), translate(d, a, 8))
            assert set(out) == wanted
            if a == 3 and i == 2:
                assert all((res == (0, 1)) == (t % 2 == 0) for t, res in enumerate(out))


def divisors(n):
    small = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return set(small) | {n//d for d in small}


def check_no_r4():
    checked = 0
    for b in TARGETS:
        for r in range(3):
            target = b / (10**r)
            for i in (1, 2):
                n, d = MAPS[i]
                poly = [a*target.denominator-(d[j] if j < len(d) else 0)*target.numerator
                        for j, a in enumerate(n)]
                assert poly[0] and poly[-1]
                for p in divisors(abs(poly[0])):
                    for q in divisors(abs(poly[-1])):
                        if gcd(p, q) == 1:
                            for sign in (1, -1):
                                x = Fraction(sign*p, q)
                                assert evaluate(poly, x) != 0
                checked += 1
    return checked


def check_one_r4():
    def fraction(n, d, p):
        return n*pow(d, -1, p) % p if d % p else p

    candidates = {(b, r, i): set(range(PERIOD)) for b in TARGETS for r, i in ((0, 2), (2, 1))}
    for p in PRIMES:
        assert p > 5 and all(p % j for j in range(2, isqrt(p)+1))
        assert pow(10, PERIOD, p) == 1
        for r, i in ((0, 2), (2, 1)):
            n, d = MAPS[i]
            image = set()
            for x in range(p+1):
                if x == p:
                    y = p if i == 1 else 10 % p
                else:
                    a, h = evaluate(n, x) % p, evaluate(d, x) % p
                    assert a or h  # reduction is defined throughout P^1(F_p)
                    y = fraction(a, h, p)
                if y == p:
                    image.add(10 % p)  # R4(infinity)
                else:
                    y = y*10**r % p
                    image.add(fraction(150+50*y, 11+5*y, p))
            for b in TARGETS:
                remain = candidates[b, r, i]
                start = fraction(b.numerator, b.denominator, p)
                inv10 = pow(10, -1, p)
                candidates[b, r, i] = {k for k in remain if start*pow(inv10, k, p) % p in image}
    for (b, r, i), remain in candidates.items():
        assert remain == ({PERIOD-1} if (b, r, i) == (1, 2, 1) else set())
    return {str(k): sorted(v) for k, v in candidates.items()}


def check_unrestricted_prime_obstructions():
    primes = [p for p in range(7, 98) if all(p % j for j in range(2, isqrt(p)+1))]
    n, d = MAPS[2]
    result = [[p for p in primes if all(evaluate(poly, t) % p for t in range(p))]
              for poly in (n, d)]
    assert result == [[7, 11, 13, 19, 23, 29, 37, 41, 47, 53, 61, 67, 79, 83, 89],
                      [7, 13, 19, 31, 37, 59, 61, 79, 97]]
    return result


def check_unrestricted_example():
    target = Fraction(-11, 5)
    for letter in (4, 0, 4, 0, 0):
        target = target / 10 if letter == 0 else (11*target-150)/(50-5*target)
    assert target == Fraction(-467081, 15685500)
    assert all(n % j for n in (467081, 10457) for j in range(2, isqrt(n)+1))
    assert 467081 % 40 == 1 and 3*10457 == 31371
    assert pow(19, (10457-1)//2, 10457) == 1
    p = 29
    n, d = MAPS[1]
    assert target.denominator % p  # no projective preimage at infinity
    assert all((evaluate(n, x)*target.denominator-evaluate(d, x)*target.numerator) % p
               for x in range(p))


def finite_resultant(f, g):
    m, n = len(f)-1, len(g)-1
    size = m+n
    matrix = [[0]*j + list(reversed(f)) + [0]*(n-1-j) for j in range(n)]
    matrix += [[0]*j + list(reversed(g)) + [0]*(m-1-j) for j in range(m)]
    prev, sign = 1, 1
    for j in range(size-1):
        pivot = next(i for i in range(j, size) if matrix[i][j])
        if pivot != j:
            matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
            sign = -sign
        for i in range(j+1, size):
            for k in range(j+1, size):
                a = matrix[i][k]*matrix[j][j]-matrix[i][j]*matrix[j][k]
                assert a % prev == 0
                matrix[i][k] = a // prev
        prev = matrix[j][j]
    return sign*matrix[-1][-1]


def check_thue_mahler_data():
    resultants = (2**16*3**2*5**8, 2**56*3**6*5**12)
    for i, expected in enumerate(resultants, 1):
        n, d = MAPS[i]
        assert abs(finite_resultant(n, d)) * abs(n[-1])**(len(n)-len(d)) == expected
    n, d = MAPS[1]
    for c in (Fraction(-16, 5), Fraction(0)):
        values = [evaluate(n, x)-c*evaluate(d, x)
                  for x in (-1000, -8, Fraction(-3, 2), Fraction(1, 2), 2)]
        assert [1 if a > 0 else -1 if a < 0 else 0 for a in values] == [1, -1, 1, -1, 1]
    n, d = MAPS[2]
    derivative = [0]*(len(n)+len(d)-2)
    for j, a in enumerate(n):
        for k, b in enumerate(d):
            if j != k:
                derivative[j+k-1] += (j-k)*a*b
    while not derivative[-1]:
        derivative.pop()
    derivative = [c//gcd(*derivative) for c in derivative]
    second = [j*a for j, a in enumerate(derivative) if j]
    assert finite_resultant(derivative, second) != 0


if __name__ == '__main__':
    two_adic_charts()
    print('All 2-adic charts verified.')
    print('No-R4 rational-root equations verified:', check_no_r4())
    print('R0^k R4 R0^r Ri(x)=b. Remaining k modulo 2520:')
    for case, remaining in check_one_r4().items():
        print(case, remaining)
    assert (PERIOD // 2) % 18 == 0 and pow(2, 9, 19) == 18
    print('The remaining class is excluded by quadratic reciprocity for 10^((k+1)/2)+1. See the note.')
    print('R2 excluded numerator/denominator primes through 97:', check_unrestricted_prime_obstructions())
    check_unrestricted_example()
    print('Example with two R4 letters verified.')
    check_thue_mahler_data()
    print('Homogeneous resultants, four real roots, and simple critical points verified.')
