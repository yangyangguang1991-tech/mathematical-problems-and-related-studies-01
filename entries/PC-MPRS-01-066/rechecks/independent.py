"""Additional checks of specific finite assertions, independent of the entry programs."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import factorial, gcd, lcm
from functools import reduce
def require(test):
    if not test:raise ArithmeticError("check failed")

def case66():
    nmax=60000
    def digit(n):
        m=10**9
        while True:
            s=sum(pow(n+j,n,m) for j in range(3))%m
            if s:
                while s%10==0:s//=10
                return s%10
            m*=10**9
    w=bytes(digit(i)for i in range(1,nmax+1))
    def bound(n):
        if n<4:return (0,9,40,66)[n]
        if n<=20:return 16*n+20
        if n<=100:return 12*n+100
        if n<=500:return 8*n+500
        a=500
        while 10*a<=n:a*=10
        if n<=2*a:return 16*n-7*a
        if n<=3*a:return 9*n+7*a
        return 8*n+10*a
    lengths=list(range(1,33))+[49,99,100,101,499,500,501,999,1000,1001,1499,1500,1501,2000]
    attained=[]
    for k in lengths:
        count=len({w[i:i+k] for i in range(nmax+1-k)})
        require(count<=bound(k))
        if count==bound(k):attained.append(k)
    print("066: factor counts on",nmax,"actual digits, attained",len(attained),"of",len(lengths),"predicted values. Short of the bound at",sorted(set(lengths)-set(attained)))

if __name__=="__main__":
    case66()
