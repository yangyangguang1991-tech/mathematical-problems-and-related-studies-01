"""Exact checks of the congruence reduction and the five explicit density bounds."""
import json
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm, prod


def prime(k):
    return k >= 2 and all(k % d for d in range(2, isqrt(k) + 1))


@lru_cache(maxsize=None)
def odd_denominator(n):
    factors=set()
    for d in range(1,isqrt(n)+1):
        if n % d == 0:
            for e in (d,n//d):
                if e % 2 == 0 and prime(e+1):
                    factors.add(e+1)
    return prod(factors)


def small_witnesses(limit):
    primes=bytearray([1])*(limit+1)
    primes[:2]=bytes(2)
    for p in range(2,isqrt(limit)+1):
        if primes[p]:
            primes[p*p::p]=bytes((limit-p*p)//p+1)
    marked=bytearray(limit+1)
    marked[3::2]=bytes([1])*((limit-1)//2)
    for q in range(3,limit+1,2):
        if primes[q]:
            for m in range(q,limit+1,q-1):
                if m % q: marked[m]=0
    return [m for m in range(3,limit+1,2) if marked[m]]


def check():
    classes = positive = zero = 0
    values=small_witnesses(1_000_000)
    assert len(values)==50658
    extra={65:7595511,88:11575785,92:1684245,95:14225871,112:1560130545,
           113:1949703,115:7074111,125:38905251,130:7595511,131:1378383,145:1115631}
    for modulus in range(1, 151):
        witnesses={m % modulus for m in values}
        if modulus in extra:
            m=extra[modulus]
            assert m % modulus==1 and 1 not in witnesses and m % 2==1
            assert m % odd_denominator(m-1)==0
            witnesses.add(1)
        allowed=set()
        for residue in range(modulus):
            classes += 1
            if modulus % 2 == 0 and residue % 2 == 0:
                zero += 1
                continue
            full = lcm(2, modulus)
            c = residue if residue % 2 else residue + modulus
            g = gcd(c - 1, full)
            b = odd_denominator(g)
            shared=gcd(full,b)
            compatible = c % shared == 0
            if not compatible:
                zero += 1
                continue
            positive += 1
            allowed.add(residue)
            step=b//shared
            jump=0 if step==1 else (-c//shared)*pow(full//shared,-1,step) % step
            m=c+full*jump
            assert m % b == 0 and m % full == c
            v = (m - 1) // g
            reduced_modulus = lcm(full // g, b)
            assert gcd(v, reduced_modulus) == 1
            assert gcd(g, b) == 1 and g * reduced_modulus == lcm(full, b)
        assert witnesses==allowed, (modulus,witnesses^allowed)
    five = Fraction()
    halves = []
    for a, phi in enumerate((2, 8, 8, 128, 128), start=1):
        b = odd_denominator(2 ** a)
        assert sum(gcd(v, b) == 1 for v in range(b)) == phi
        rough_mid = Fraction(56, 86000) * Fraction(37, 100) ** a
        five += rough_mid * (1 - Fraction(19 * 2 ** a, 990)) / (2 ** a * phi)
        if a <= 2:
            halves.append(rough_mid * Fraction((96, 92)[a-1], 100) / 2 ** (a-1))
    assert halves == [Fraction(777, 3359375), Fraction(220409, 5375000000)]
    assert five == Fraction(1207356655667519, 19814400000000000000)
    assert five > Fraction(1, 16500)
    return {"moduli": 150, "classes": classes, "positive_criterion": positive,
            "witnesses_up_to_million":len(values),"extra_witness_classes":len(extra),
            "zero_criterion_or_even": zero, "five_layer_lower": str(five),
            "half_index_lower_bounds": [str(x) for x in halves]}


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
