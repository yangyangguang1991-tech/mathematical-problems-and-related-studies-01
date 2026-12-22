"""Recover the three first critical constants by two modular calculations."""
from fractions import Fraction as F
from math import gcd, isqrt

def drop(n,q):
    assert n>0
    while not n%10:
        n//=10
    return n%q

def direct(n,q):
    # Increase the precision until the first nonzero digit is visible.
    v=sum(pow(n+i,n,q) for i in range(3))%q
    if v and v%10:
        return v
    t=1
    while not v or v%10==0:
        t*=10
        v=sum(pow(n+i,n,t*q) for i in range(3))%(t*q)
        if v%t==0 and v//t%10:
            return (v//t)%q
    raise AssertionError(n)

def cyclic(k,p):
    q=10**k
    P=q*q
    U=0
    for j in range(1,P+1):
        n=P+j
        block=q if (n+1)%(5*q)==0 else direct(n,q)
        U=(U*q+block)%p
    return U

def reverse_crt(p):
    # At width three the nonexceptional terms have at most three zeros.
    a,b=64,15625
    inv=pow(a,-1,b)
    U=0
    for n in range(3*10**6,2*10**6,-1):
        if (n+1)%5000==0:
            block=1000
        else:
            r=sum(pow(n+i,n,a) for i in range(3))%a
            s=sum(pow(n+i,n,b) for i in range(3))%b
            block=drop(r+a*((s-r)*inv%b),1000)
        U=(U+block*pow(1000,3*10**6-n,p))%p
    return U

def main():
    for k,correction in enumerate((F(0),F(-1,2),F(-1501,2000)),1):
        q=10**k
        small=[drop(sum((n+i)**n for i in range(3)),q) for n in range(1,2*k)]
        later=[direct(n+q*q,q) for n in range(1,2*k)]
        assert sum(F(a-b,q**i) for i,(a,b) in enumerate(zip(small,later),1))==correction
        print("prefix",k,small,later,correction)
    for p in (7,13):
        assert next(i for i in range(1,p) if pow(10,i,p)==1)==6
    p=9091
    assert all(p%j for j in range(2,isqrt(p)+1))
    assert next(i for i in range(1,11) if pow(10,i,p)==1)==10
    v=(10**10-1)//p
    assert gcd(v,p)==1 and v*150000%p==33
    U=cyclic(3,p)
    U2=reverse_crt(p)
    assert U==U2==8097
    print("period numerator modulo 9091",U,U2)
    two=pow(2,-1,p)
    residue=[]
    A=0
    for m in range(1,11):
        t=pow(10,m,p)
        A=(10*A+sum(j for j in range(1000) if j%10))%p
        assert A==50000*(t-1)%p
        V=(pow(10,1500000*10**m,p*p)-1)%(p*p)
        assert V%p==0 and V//p==33*t%p
        Y=pow(10,15000*10**m,p*p)
        S=sum(pow(Y,i,p*p) for i in range(100))
        T=sum(pow(Y,10*i,p*p) for i in range(10))
        N=(Y*S*S-9*Y**10*T*T-9*Y**100)%(p*p)
        assert N==p
        w=(U*(10**m//2)*V-1000*(A*V+N))%(p*p)
        assert w%p==0 and w//p==((U*t*two-1000*A)*33*t-1000)%p
        residue.append(w//p)
    assert residue==[7538,2643,7266,1651,6508,1171,2610,6936,7442,781]
    print("ten phases",residue)
    print("constants",90,28800,9000*F(2000,p)**5)

if __name__=="__main__":
    main()
