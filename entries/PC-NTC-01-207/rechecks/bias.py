"""Check the square-index formulas and a rational interval for the bias."""
from math import isqrt, gcd, prod
from fractions import Fraction

def chi(a):
    assert a % 2
    return 1 if a%8 in (1,3) else -1

def expand(d,N):
    # Divide E(q^d) by E(q) using the pentagonal theorem.
    terms = [(j*(3*j+s)//2, (-1)**j)
             for j in range(1,isqrt(N)+2) for s in (-1,1)
             if j*(3*j+s)//2<=N]
    a = [1]+[0]*N
    for i,v in terms:
        if d*i<=N:
            a[d*i]=v
    for i in range(1,N+1):
        for j,v in terms:
            if j>i:
                break
            a[i]-=v*a[i-j]
        a[i] %= 32
    return a

def factors(t):
    for p in range(3,t+1,2):
        if t==1:
            break
        k=0
        while t%p==0:
            k+=1
            t//=p
        if k:
            yield p,k

def main():
    N=32768
    b=expand(4,N)
    q=expand(2,N)
    for n in range(N+1):
        assert b[n]%2 == (isqrt(8*n+1)**2==8*n+1)
        assert q[n]%2 == (isqrt(24*n+1)**2==24*n+1)
    for t in range(1,isqrt(8*N+1)+1,2):
        f=list(factors(t))
        def mul(i):
            return prod(2*k+1 for p,k in f if p%8==i)
        def sign(i):
            return (-1)**sum(k for p,k in f if p%8==i)
        x=b[(t*t-1)//8]
        assert (x-mul(1)*(mul(3)+sign(3)-sign(5)))%8==0
        assert chi(x)==(-1)**sum(k//2 for p,k in f if p%8 in (1,3))
        for d,R in [(16,(mul(1)*mul(5)-1)//2),
                    (64,(mul(1)*(mul(5)+sign(5))-2)//4),
                    (32,(mul(1)*(mul(3)+sign(3))-2)//4)]:
            expected=sum(isqrt(t*t-d*y*y)**2==t*t-d*y*y
                         for y in range(1,isqrt((t*t-1)//d)+1))
            assert R==expected
    print("Parity through",N,"and representations through t =",t)
    table={1:3,5:1,7:1,11:3,13:5,17:7,19:3,23:1}
    count=0
    for t in range(1,isqrt(24*N+1)+1):
        if gcd(t,6)>1:
            continue
        y=q[(t*t-1)//24]
        f=list(factors(t))
        if f==[(t,1)]:
            assert y%8==table[t%24]
        assert (y-prod(q[(p**(2*k)-1)//24] for p,k in f))%16==0
        for p in range(25,24*N//(t*t)+2,24):
            if t%p and all(p%i for i in range(2,isqrt(p)+1)):
                z=q[(p*t*t-1)//24]
                assert z%4==2 and (z-y*q[(p-1)//24])%16==0
                count+=1
    print("Prime times square tests",count)
    D=10**23
    M=8*40000
    v=sum(D//(n*n) for n in range(1,M+1))
    w=sum(chi(n)*(D//(n*n)) for n in range(1,M+1,2))
    # Integral bounds on the zeta tail. Partial sums of the character
    # after a full period have absolute value at most two.
    zlo=Fraction(v,D)+Fraction(1,M+1)
    zhi=Fraction(v+M,D)+Fraction(1,M)
    llo=Fraction(w-M,D)-Fraction(2,(M+1)**2)
    lhi=Fraction(w+M,D)+Fraction(2,(M+1)**2)
    lo,hi=zlo/(2*lhi),zhi/(2*llo)
    assert llo>0
    scale=10**11
    print("Bias in",int(lo*scale),int(hi*scale)+1,"divided by",scale)
    assert Fraction(772462325,10**9)<lo<hi<Fraction(772462326,10**9)
    for p in [3,11,17]:
        x=Fraction(1,p)
        for k in range(8):
            m=(1-x)*sum((-1)**((k+i)//2)*x**i for i in range(4))/(1-x**4)
            assert m==(-1)**(k//2)*((1-x)**2 if k%2 else 1-x*x)/(1+x*x)
    print("Shifted local factors checked")
    tests=0
    for p in (5,29,73,97):
        for n in range(1,(N-(p*p-1)//24)//p+1):
            if n%p==0:
                continue
            u=p+24*n
            raw=[(ell,k) for ell,k in factors(u) if k%2]
            good=(len(raw)==1 and raw[0][0]%24==p%24 and raw[0][1]%4==1)
            index=(p*u-1)//24
            assert (q[index]%8==4)==good
            if not good:
                continue
            ell,k=raw[0]
            t=isqrt(u//ell)
            assert ell*t*t==u
            for h in (1,p,p*p,2,3,6,9,25,49,125,169,841,29**4):
                M=24*h
                b=p+24*(n%h)
                g=gcd(b,M)
                m=M//g
                assert g%p
                if M%ell:
                    assert gcd(t*t,M)==g
                    assert (ell-(b//g)*pow(t*t//g,-1,m))%m==0
                else:
                    a=0
                    while M%ell**(a+1)==0:
                        a+=1
                    if b%ell**a:
                        assert k<a and b%ell**k==0 and b%ell**(k+1)
                    else:
                        assert gcd((ell*t)**2,M)==g
                tests+=1
    assert q[6]%8==4          # p=5, h=29^2, r=1
    assert all(q[5*n+1]%8!=4 for n in range(3,N//5+1,49) if n%5)
    print("Progression reductions",tests)
if __name__=="__main__":
    main()
