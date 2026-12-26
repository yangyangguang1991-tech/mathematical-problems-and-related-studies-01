"""Compute the two exceptional local orders independently by Hensel lifting."""
from fractions import Fraction as F
from math import factorial

def poly(p,h):
    # Terms of degree j past this truncation vanish modulo p^h.
    q=p**h
    if p==2:
        coeff=[F(4**j,2)*(F(1,j+1)+F(1,factorial(j))) for j in range(h+4)]
    else:
        coeff=[F(2*9**(j-1),3)*(F(1,j+1)-F((-1)**j,factorial(j)))
               for j in range(1,h+5)]
    return [c.numerator*pow(c.denominator,-1,q)%q for c in coeff]

def at(coef,x,q):
    y=0
    for a in coef[::-1]:
        y=(a+x*y)%q
    return y

def roots(p,h):
    coeff=poly(p,h)
    a=0
    mods=[]
    for j in range(h):
        q=p**(j+1)
        a,=[x for x in range(a,q,p**j) if at(coeff,x,q)==0]
        mods.append(a)
    return a,mods

def orderexp(z,p,h):
    n=0
    q=p**h
    while z%q!=1:
        z=pow(z,p,q)
        n+=1
        assert n<=h
    return n

def limited_v(x,p,h):
    return sum(x%p**i==0 for i in range(1,h+1))

def multiplier(b,p,h):
    q=p**h
    # The order of b-1 modulo 2*q divides 2*q for these two families.
    T=1
    for i in range(h+1):
        T=pow(b-1,T,2*q)
    D=2*b**(h+1)
    den=D*b
    return T*((pow(b-1,D,den*q)-1)//den)%q

def main():
    cases=0
    for p in (2,3):
        a,mods=roots(p,16)
        print("lift",p,mods)
        for u in range(1,221):
            if u%p==0:
                continue
            b=p*p*u
            if b%2:
                continue
            for r in range(2,8):
                h=2*r-int(p==2)
                z=multiplier(b,p,h)
                d=limited_v(u-a,p,h)
                if p==2:
                    exp=max(1,h-1-d)
                else:
                    exp=max(0,h-3-d)
                assert orderexp(z,p,h)==exp,(b,p,r,z,d,exp)
                cases+=1
    print("orders checked",cases)

if __name__=="__main__":
    main()
