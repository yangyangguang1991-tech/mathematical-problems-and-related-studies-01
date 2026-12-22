"""Rational envelope for the explicit modulus bound, standard library only."""
from math import isqrt
from fractions import Fraction as F


if not __debug__:
    raise SystemExit("Enable assertions.")


def primes():
    for p in range(2,501):
        if all(p%d for d in range(2,isqrt(p)+1)):
            yield p


def reciprocal(p,e):
    if p==2:
        return F(48)
    if p==3:
        return F(12)
    return F(2*p,p-(1 if e==1 else 3))


def main():
    assert F(7,6)**14<2**5
    assert (2*F(23,22)*F(1000,497)**2)**14<500**5
    bound=F(240)**14
    used=0
    for p in primes():
        f=1+F(100000,isqrt(10**10*p))
        worst=max([F(1)]+[((e+1)*f*reciprocal(p,e)**2)**14/p**(5*e)
                           for e in range(1,11)])
        if worst>1:
            bound*=worst
            used+=1
    print("Nontrivial factors",used)
    print("Bit length of floor of envelope",int(bound).bit_length())
    assert bound<2**1174
    print("Necessary upper bound for equality c < 2^587")


if __name__=="__main__":
    main()
