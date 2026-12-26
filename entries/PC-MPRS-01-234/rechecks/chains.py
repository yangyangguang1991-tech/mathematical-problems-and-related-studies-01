"""Finite checks for the admissible forms and the two-divisor witness."""
from math import gcd,lcm,isqrt


def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))


def check_class(m,a,k=4):
    ell=next(p for p in range(3,300) if prime(p) and (p-1)%m==0)
    # For the small protocol, use the same fixed auxiliary primes throughout.
    factors=[]
    for j in range(1,k+1):
        e=ell**j
        b=a-1
        while b==0 or (b-1)%ell or not prime(1+e*b):
            b+=m
        factors.append(b)
    B=lcm(*factors)
    assert gcd(B,m)==gcd(a-1,m)
    for p in range(2,k+1):
        if prime(p) and p!=ell and m%p:
            B=lcm(B,p)
    M=lcm(B,ell,m)
    # Find a solution by successively merging congruences.
    x,y=0,B
    for b,d in [(1,ell),(a-1,m)]:
        g=gcd(y,d)
        assert (b-x)%g==0
        x+=y*((b-x)//g*pow(y//g,-1,d//g)%(d//g))
        y=lcm(y,d)
    assert y==M
    for p in range(2,100):
        if prime(p):
            assert any(all((1+ell**j*(x+M*t))%p for j in range(1,k+1)) for t in range(p))
    for t in range(1,5):
        n=x+M*t
        for j in range(2,k+1):
            p=1+ell**j*n
            q=1+ell**j*factors[j-1]
            assert p%m==a%m and prime(q) and q<p
            for i in range(1,j):
                assert lcm(ell**i*n,q-1)==p-1


def direct(p):
    if p<5:
        return False
    t=(p-1)//2
    return lcm(*(j for j in range(1,t) if t%j==0 and prime(2*j+1)))==t


if __name__=="__main__":
    cases=0
    for m in range(1,8):
        for a in range(1,m+1):
            if gcd(a,m)==1:
                check_class(m,a)
                cases+=1
    print("Reduced classes tested with four forms",cases)
    # Use q=3 mod 4 with the earlier witness 2q-1 from Theorem 5.
    cnt=0
    for q in range(7,5000,4):
        p=2*q-1
        if prime(q) and prime(p):
            assert direct(p)
            cnt+=1
    print("Earlier two-prime witnesses below 10000",cnt)
    print("Two-divisor examples")
    for p,q,r in [(13,5,7),(61,13,31)]:
        assert lcm(q-1,r-1)==p-1
        assert all(prime(x) for x in (p,q,r)) and direct(p)
        print(p,q,r)
