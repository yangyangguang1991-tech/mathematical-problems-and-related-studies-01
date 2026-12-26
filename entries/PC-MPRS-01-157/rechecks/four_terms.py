"""Finite checks for the four-term substitution and the odd square equation."""
from fractions import Fraction
from math import gcd, isqrt
from collections import defaultdict

def weights():
    count = groups = 0
    for D in range(25):
        parts = defaultdict(list)
        for i in range(D+1):
            for j in range(D+1-i):
                k = D-i-j
                s = 2*i+j
                parts[s].append((i,j,k))
        assert len(parts) == 2*D+1
        for s,terms in parts.items():
            groups += 1
            count += len(terms)
            assert len({i for i,j,k in terms}) == len(terms)
            for i,j,k in terms:
                assert j == s-2*i and k == D-s+i
                # Even if D-s is negative, both sides agree over the rationals.
                for A,J in [(33,-7),(129,-15),(513,-31)]:
                    value = A**i*(-2)**j*J**k
                    assert value == (-2)**s*Fraction(J)**(D-s)*Fraction(A*J,4)**i
    print('degrees 0 through 24:',count,'monomials in',groups,'weight groups')

def square():
    found = []
    trials = 0
    # Test every 1 <= m < a <= 96 and every 1 <= ell <= 2a.
    # The loop includes exponents above the necessary bound ell <= a.
    for a in range(2,97):
        for m in range(1,a):
            M = 1 << m
            A = 1 + (1 << (2*(a-m)+3))
            for ell in range(1,2*a+1):
                trials += 1
                J = 1-(1 << (ell+2))
                r = 2*a+1-ell
                N = (M-1)**2 + (1 << (ell+2))*((1 << r)-1)
                assert N == A*M*M-2*M+J and gcd(2*M,J)==1
                W = isqrt(N)
                if W*W==N:
                    assert ell<=a
                    found.append((a,m,r,ell,W))
    assert found == [(2,1,4,1,11),(4,2,6,3,45),(6,1,12,1,181),(6,2,11,2,181)]
    print('tuples tested:',trials)
    print('a m r ell W')
    for row in found:
        print(*row)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Use Python without optimization')
    weights()
    square()
