"""Additional checks of specific finite assertions, independent of the entry programs."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import factorial, gcd, lcm
from functools import reduce
def require(test):
    if not test:raise ArithmeticError("check failed")

def case74_77():
    # Use ordinary integer exponentiation and strip whole base factors.
    def evaluate(b,k,P,n):
        v=n**P(n)
        while v%(b**128)==0:v//=b**128
        while v%b==0:v//=b
        return v%(b**k)
    checked=0;classes={}
    for p in (2,3,5,7):
        for a in range(1,5):
            for k in (1,2,3):
                Q=p**(a*k);q=a*k
                if Q>64:continue
                order=(p-1)*p**(q-1) if p>2 or q<3 else 2**(q-2)
                L=lcm(a,order)
                M=L
                while M%p==0:M//=p
                polynomials=[lambda n,c=c,j=j,M=M:c+j*M*n for c in (L,2*L) for j in range(4)]
                if p==2 and a==4 and k==1:polynomials+=[lambda n: n*(n-1)*(n-3)+4]
                for P in polynomials:
                    seq=[evaluate(p**a,k,P,n) for n in range(1,2*Q+1)]
                    require(seq[:Q]==seq[Q:])
                    t=next(i for i in range(1,Q+1) if seq[i:]==seq[:-i])
                    allowed={1}|{p**j for j in range(2 if p>2 else 3,q+1)}
                    if p==2 and (q==2 or (a,k)==(4,1)):allowed.add(4)
                    require(t in allowed)
                    checked+=1
                    classes.setdefault((p,a,k),set()).add(t)
    print("074 and 077: direct integer checks of",checked,"positive polynomial cases on",len(classes),"prime-power grids.")
    require(4 in classes[2,4,1])
    print("Observed least periods for base 16 and width 1:",sorted(classes[2,4,1]))

if __name__=="__main__":
    case74_77()
