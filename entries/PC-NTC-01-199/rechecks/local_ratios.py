"""Compare the local formula against the definition for all unit products."""

from math import gcd
from fractions import Fraction as F


def parameters(n):
    m=n
    for p in range(2,n+1):
        if m==1:
            return
        if m%p:
            continue
        k=0
        while m%p==0:
            m//=p
            k+=1
        yield p,k


def ratio(a,p,k):
    if p==2:
        if k<3:
            return F(1)
        if a%8 in (3,7):
            return 1/ratio(-a,p,k)
        if a%8==5:
            return F(2 if k==3 else 1,1 if k<=4 else 2)
        num = 2 if k<=4 else (2**(k-4)+(-1)**(k-1))//3+3
        return F(num,2**(k-3))
    if p%4==1:
        return F(1)
    r=F(p+1,p-1)
    for j in range(2,k+1):
        r -= F(3+(-1)**j,p**(j-1))
    return r if pow(a,(p-1)//2,p)==1 else 1/r


def direct(a,n,points):
    u=len({(x+a*y)%n for x,y in points})
    v=len({(x-a*y)%n for x,y in points})
    q=F(1)
    for p,k in parameters(n):
        q*=ratio(a,p,k)
    assert q==F(u,v),(a,n,u,v,q)
    return u,v


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    tests=0
    first=None
    for n in range(1,401):
        points=[(x,pow(x,-1,n)) for x in range(1,n+1) if gcd(x,n)==1]
        for a,y in points:
            u,v=direct(a,n,points)
            tests+=1
            if first is None and a==1 and u==v and any(p%4==3 for p,k in parameters(n)):
                first=(n,u,v)
    print("All unit products through 400",tests)
    assert first==(192,8,8)
    print("First tie with a prime equal to 3 modulo 4 and both counts",first)
    tests=0
    for p in (2,3,7,11,19):
        n=p
        while n<=100000:
            if n>400:
                points=[(x,pow(x,-1,n)) for x in range(1,n+1) if gcd(x,n)==1]
                for a in range(1,9):
                    if a%p:
                        direct(a,n,points)
                        tests+=1
            n*=p
    print("Additional prime-power cases",tests)
