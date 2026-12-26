"""Additional checks of specific finite assertions, independent of the entry programs."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import factorial, gcd, lcm
from functools import reduce
def require(test):
    if not test:raise ArithmeticError("check failed")

def case59():
    # The valuation type of a positive integer depends on its last nonzero digit.
    # At modulus 10^d the only ambiguous class for one argument is zero.
    d=5
    T=10**d
    def digit(x):
        if not x:return -1
        while x%10==0:x//=10
        return gcd(x,10)
    w=[digit(i) for i in range(T)]
    # Independent CRT check by raising the unpadded part to the full exponent.
    for k in range(1,6):
        M=10**max(2,k)
        for i in range(1,10001):
            u=i
            while u%10==0:u//=10
            y=pow(u,M*i,10**k)
            require(all(y%p**k==(0 if i0%p==0 else 1) for p in [2,5] for i0 in [u]))
    for h in [1,2,3,4,5,9,10,20,50,130,250,400,777,1000,5000,8000]:
        H=h
        while H%10==0:H//=10
        expected=Fraction({1:41,2:14,5:44}[gcd(H,10)],45*(h//H))
        count=sum(w[i]!=w[(i+h)%T] for i in range(T) if i and (i+h)%T)
        require(count<=expected*T<=count+2)
    print("059: 50000 direct CRT checks and 16 rational density brackets.")

if __name__=="__main__":
    case59()
