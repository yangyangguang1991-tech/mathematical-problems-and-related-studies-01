"""Exact arithmetic for the longest positive plateau of OEIS A264597. Python 3.9+."""
import argparse
import json
from fractions import Fraction
from functools import lru_cache
from itertools import count
from math import isqrt


def inverse(n):
    return Fraction(1, n)


@lru_cache(maxsize=2048)
def odd_prime(n):
    return n >= 3 and n % 2 == 1 and all(n % d for d in range(3, isqrt(n) + 1, 2))


def primes(start=3, stop=None):
    """Odd primes in [start, stop), or an infinite iterator when stop is None."""
    start = max(3, start) | 1
    candidates = count(start, 2) if stop is None else range(start, stop, 2)
    return (p for p in candidates if odd_prime(p))


def prime_allowed(n, p):
    """p is an odd prime. A zero discriminant also has a root."""
    return pow((n*n - 4) % p, (p-1)//2, p) in (0, 1)


def square_allowed(n, p):
    disc = (n*n - 4) % (p*p)
    return disc == 0 or (disc % p != 0 and prime_allowed(n, p))


def reciprocal_gaps(moduli):
    return (inverse(a) - inverse(b) for a, b in zip(moduli, moduli[1:]))


def close_basis(p, q):
    if not (odd_prime(p) and odd_prime(q) and p < q < 2*p):
        raise ValueError("p and q must be odd primes with p < q < 2p")
    return sorted({p, q, p*p, p*q, *primes(q+1, p*q)})


def close_spectrum(p, q):
    basis = close_basis(p, q)
    floor_gap = max(reciprocal_gaps(basis))
    values = {inverse(p) - inverse(q)} if inverse(p)-inverse(q) >= floor_gap else set()
    for index, a in enumerate(basis[1:], 1):
        for b in basis[index+1:]:
            gap = inverse(a) - inverse(b)
            if gap >= floor_gap:
                values.add(gap)
    return sorted(values)


def row_slope(n):
    """Return Y(n), with the first two admissible moduli, for an integer n."""
    if n % 2 == 0:
        if prime_allowed(n, 3):
            b = 3
        elif n % 4 == 2:
            b = 4
        else:
            b = next(q for q in primes(5) if prime_allowed(n, q))
        return inverse(2)-inverse(b), 2, b
    allowed_primes = (p for p in primes() if prime_allowed(n, p))
    p = next(allowed_primes)
    second_prime = next(allowed_primes)
    b = min(p*p, second_prime) if square_allowed(n, p) else second_prime
    if b >= 2*p:
        return inverse(p)-inverse(b), p, b
    basis = close_basis(p, b)
    actual = [c for c in basis if c in (p, b, p*b)
              or (c == p*p and square_allowed(n, p))
              or (c != p*p and prime_allowed(n, c))]
    return max(reciprocal_gaps(actual)), p, b


def jump_columns(n):
    """Enumerate positive determinant-one matrices, using their lower-left divisors."""
    if n < 2:
        raise ValueError("trace must be at least 2")
    if n == 2:
        return [0]
    totals = [0] * (n - 1)
    for a in range(1, n):
        product = a * (n-a) - 1
        for c in range(1, isqrt(product)+1):
            other, remainder = divmod(product, c)
            if remainder:
                continue
            totals[(a-1)//c] += 1
            if other != c:
                totals[(a-1)//other] += 1
    return [j for j in range(n-2) if totals[j] > totals[j+1] > 0]


def trace_record(n):
    jumps = jump_columns(n)
    length = max((b-a for a, b in zip(jumps, jumps[1:])), default=0)
    y, p, b = row_slope(n)
    return {"trace": n, "jumps": jumps, "K": length, "Y": str(y),
            "first_moduli": [p, b], "K/n": str(Fraction(length, n)),
            "K-nY": str(length - n*y)}


def integer_reciprocal(value):
    return value.denominator if value.numerator == 1 else None


def odd_witness(y):
    if y == 0:
        return {"limit": "first modulus tends to infinity"}
    if not 0 < y <= inverse(3):
        return None
    p = integer_reciprocal(y)
    if p is not None and odd_prime(p):
        return {"first": p, "limit": "second modulus tends to infinity"}
    if y.numerator % 2 or y.denominator % 2 == 0:
        return None
    for p in primes(stop=y.denominator//y.numerator + 1):
        difference = inverse(p) - y
        if difference <= 0:
            continue
        b = integer_reciprocal(difference)
        if b is not None and b >= 2*p and (b == p*p or odd_prime(b)):
            return {"first": p, "second": b}
        for q in primes(p+1, 2*p):
            basis = close_basis(p, q)
            if y < max(reciprocal_gaps(basis)):
                continue
            members = set(basis)
            for a in basis:
                remainder = inverse(a) - y
                if remainder <= 0:
                    break
                b = integer_reciprocal(remainder)
                if b in members and (a != p or b == q):
                    return {"first": p, "second": q, "gap_endpoints": [a, b]}
    return None


def membership(y):
    y = Fraction(y)
    even = None
    if y == inverse(2):
        even = {"limit": "second modulus tends to infinity"}
    elif 0 < y < inverse(2):
        b = integer_reciprocal(inverse(2)-y)
        if b is not None and (b == 4 or odd_prime(b)):
            even = {"first": 2, "second": b}
    return {"value": str(y), "even": even, "odd": odd_witness(y)}


def prime_weight(p):
    return Fraction(p+1, 2*p)


def square_weight(p):
    return Fraction(p*(p-3)//2+2, p*p)


def blocked_prime_weight(bound, exception=None):
    weight = Fraction(1)
    for ell in primes(stop=bound):
        if ell != exception:
            weight *= 1-prime_weight(ell)
    return weight


def second_weight(p, b):
    """Conditional on an odd trace, probability that its first two moduli are p,b."""
    blocked = blocked_prime_weight(b, exception=p)
    if b == p*p:
        return blocked * square_weight(p)
    first = prime_weight(p)
    if p*p < b:
        first -= square_weight(p)
    return blocked * first * prime_weight(b)


def close_weight(p, q, target):
    """Probability of the exact maximum conditional on this close first pair."""
    first_gap = inverse(p)-inverse(q)
    upper = max(first_gap, inverse(q)-inverse(p*q))
    if target > upper:
        return Fraction(0)
    basis = close_basis(p, q)
    if target < max(reciprocal_gaps(basis)):
        return Fraction(0)
    keep = []
    for c in basis:
        if c in (p,q,p*q):
            keep.append(Fraction(1))
        elif c == p*p:
            keep.append(square_weight(p)/prime_weight(p))
        else:
            keep.append(prime_weight(c))

    def cumulative(inclusive):
        # paths[j] is the probability of a valid prefix ending with j retained.
        paths = [Fraction(1)]
        for j in range(1,len(basis)):
            accepted = Fraction(0)
            skipped = Fraction(1)
            for i in range(j-1,-1,-1):
                gap = inverse(basis[i])-inverse(basis[j])
                if gap > target or (gap == target and not inclusive):
                    break
                accepted += paths[i]*skipped
                skipped *= 1-keep[i]
                if not skipped:
                    break
            paths.append(accepted*keep[j])
        return paths[-1]
    return cumulative(True)-cumulative(False)


def masses(value):
    """Weak atoms in each parity, plus the even density of exact equality."""
    y = Fraction(value)
    even = exact_even = odd = Fraction(0)
    if 0 < y < inverse(2):
        b = integer_reciprocal(inverse(2)-y)
        if b == 3:
            even = Fraction(2,3)
        elif b == 4:
            even = Fraction(1,6)
        elif b is not None and odd_prime(b):
            earlier = blocked_prime_weight(b)
            even = earlier*prime_weight(b)/2
            if b % 4 == 1:
                exact_even = earlier/(2*b)
    if 0 < y < inverse(3) and y.numerator % 2 == 0 and y.denominator % 2:
        for p in primes(stop=(y.denominator-1)//y.numerator + 1):
            b = integer_reciprocal(inverse(p)-y)
            if b is not None and b >= 2*p and (b == p*p or odd_prime(b)):
                odd += second_weight(p,b)
            for q in primes(p+1,2*p):
                conditional = close_weight(p,q,y)
                if conditional:
                    odd += second_weight(p,q)*conditional
    return {"value":str(y),"even_weak_mass":str(even),"odd_weak_mass":str(odd),
            "even_exact_equality_density":str(exact_even)}



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--trace", type=int, help="exact row, including internal jumps")
    action.add_argument("--value", type=Fraction, help="test a rational value in both spectra")
    action.add_argument("--mass", type=Fraction, help="conditional weak atom masses and even exact-hit density")
    action.add_argument("--close", nargs=2, type=int, metavar=("P", "Q"),
                        help="all legal maxima for a close pair of odd primes")
    args = parser.parse_args()
    try:
        if args.trace is not None:
            result = trace_record(args.trace)
        elif args.value is not None:
            result = membership(args.value)
        elif args.mass is not None:
            result = masses(args.mass)
        else:
            result = list(map(str, close_spectrum(*args.close)))
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
