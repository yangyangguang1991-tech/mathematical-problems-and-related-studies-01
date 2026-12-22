"""Additional checks of specific finite assertions, independent of the entry programs."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import factorial, gcd, lcm
from functools import reduce
def require(test):
    if not test:raise ArithmeticError("check failed")

def case241():
    # Count labelled permutations with a distinguished subset carrying one j-cycle.
    N=550
    counts=[1]+[0]*N
    f=[factorial(i)for i in range(N+1)]
    for j in range(1,N+1):
        for n in range(N,j-1,-1):
            counts[n]+=counts[n-j]*(f[n]//(j*f[n-j]))
    q=[Fraction(v,r)for v,r in zip(counts,f)]
    d=[0]+[q[i-1]-q[i] for i in range(1,N+1)]
    require(d[30]<0)
    for i,num,den in [(31,175029166878439,223592598028800),(35,5106980147431729,6535292222384640),(36,2732059864497553,74127157152048000)]:
        require(i*i*d[i]==Fraction(num,den))
    for s in (0,1):
        F=[(n-s)**2*v for n,v in enumerate(d)]
        require(F[36]>0 and all(F[n]>F[36] for n in range(31,N+1) if n!=36))
        require(all(F[n]<F[31] for n in range(31,N+1) if n not in (31,35)))
        require((F[31]>F[35])==(s==0))
    print("241: labelled permutation recurrence verified the three exact constants and all endpoint comparisons through",N)

if __name__=="__main__":
    case241()
