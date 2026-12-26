"""Additional checks of specific finite assertions, independent of the entry programs."""
from collections import Counter
from itertools import product
from fractions import Fraction
from math import factorial, gcd, lcm
from functools import reduce
def require(test):
    if not test:raise ArithmeticError("check failed")

def case89():
    # Integral Smith reduction by Euclidean operations on whole rows and columns.
    def smith(A):
        out=[]
        while A:
            while True:
                if A[0][0]==0:
                    i,j=next((i,j)for i,row in enumerate(A)for j,z in enumerate(row) if z)
                    A[0],A[i]=A[i],A[0]
                    for row in A:row[0],row[j]=row[j],row[0]
                p=A[0][0]
                i=next((j for j in range(1,len(A))if A[j][0]),None)
                if i is not None:
                    q=A[i][0]//p
                    A[i]=[x-q*y for x,y in zip(A[i],A[0])]
                    if A[i][0]:A[i],A[0]=A[0],A[i]
                    continue
                if any(A[0][1:]):
                    A=list(map(list,zip(*A)))
                    continue
                i=next((j for j,row in enumerate(A)if any(z%p for z in row)),None)
                if i is None:break
                A[0]=[x+y for x,y in zip(A[0],A[i])]
            out.append(abs(p))
            A=[row[1:]for row in A[1:]]
        return out
    def split(u,d):
        a=u
        while gcd(a,d)>1:a//=gcd(a,d)
        return u//a,a
    cases=0
    for n,x,y in product(range(1,10),range(1,18),range(1,14)):
        g=gcd(x,y);a=x//g;d=y//g
        denom=lcm(*(x+y*j for j in range(2*n-1)))
        M=[[denom//(x+y*(i+j)) for j in range(n)]for i in range(n)]
        actual=[Fraction(z,denom)for z in smith(M)]
        predicted=[]
        for k in range(1,n+1):
            L=lcm(*range(k,2*n-k+1))
            T=lcm(*(a+d*j for j in range(k-1,2*n-k)))
            predicted.append(Fraction((d**(k-1)*split(factorial(k-1),d)[0])**2,g*lcm(T,split(L,d)[1])))
        require(predicted==actual)
        cases+=1
    print("089: all factors matched integer Smith reduction for",cases,"matrices.")

if __name__=="__main__":
    case89()
