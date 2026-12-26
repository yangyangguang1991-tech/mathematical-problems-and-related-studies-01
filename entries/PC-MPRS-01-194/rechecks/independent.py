"""Additional checks of specific finite assertions, independent of the entry programs."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import factorial, gcd, lcm
from functools import reduce
def require(test):
    if not test:raise ArithmeticError("check failed")

def case194():
    # Independent trace enumeration by the positive matrix entries themselves.
    M=256
    allowed=[set() for _ in range(M+1)]
    for c in range(2,M+1):
        residues={(j+pow(j,-1,c))%c for j in range(1,c) if gcd(j,c)==1}
        for t in residues:
            for n in range(t,M+1,c):allowed[n].add(c)
    ratios=[]
    for n in range(3,M+1):
        hist=Counter()
        for a in range(1,n):
            d=n-a
            for c in range(1,a*d):
                if (a*d-1)%c==0:
                    b=(a*d-1)//c
                    hist[(a+b)//(c+d)]+=1
        jump=[m for m in range(n)if hist[m]>hist[m+1]>0]
        k=max((v-u for u,v in zip(jump,jump[1:])),default=0)
        values=[Fraction(1,u)for u in sorted(allowed[n])]
        g=max((u-v for u,v in zip(values,values[1:])),default=0)
        # Unknown reciprocals below 1/M cannot bridge any gap above 1/M.
        if values and g>=values[-1]:
            err=abs(k-n*g)
            require(err<=Fraction(2*n,n+2))
            ratios.append((err,n))
    print("194: compared plateau and reciprocal gaps for",len(ratios),"traces. Largest observed error and trace:",max(ratios))

if __name__=="__main__":
    case194()
