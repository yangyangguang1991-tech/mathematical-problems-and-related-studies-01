"""Check the arithmetic decompositions using exact rationals and formal prime labels."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt

def verify(x,mode):
    primes=[p for p in range(2,x+1) if all(p%q for q in range(2,isqrt(p)+1))]
    def f(p,j):
        if j==0:
            return Q(1)
        if mode==0:
            return Q(p%3==1)
        if mode==1:
            return Q(j==1)
        if mode==2:
            return Q((p+3*j)%7,6)
        if mode==3:
            return Q(j%3==0)
        return Q(bool(p%2 and p%5))
    def factor(p):
        # Every positive-power list is periodic with period dividing 42, except mode 1.
        if mode==1:
            return (1-Q(1,p))*(1+Q(1,p))
        terms=sum(f(p,j)/p**j for j in range(1,43))
        return (1-Q(1,p))*(1+terms/(1-Q(1,p**42)))
    def direct(n,bound):
        v=Q(1)
        for p in primes:
            if p>bound or p>n:
                break
            j=0
            while n%p==0:
                n//=p
                j+=1
            if j:
                v*=f(p,j)
        return v
    def table(values):
        total=[Q(0)]
        for a in values:
            total.append(total[-1]+a)
        return total
    y=isqrt(x)
    start=[Q(i) for i in range(x+1)]
    euler=Q(1)
    for p in primes:
        if p>y:
            break
        after=start.copy()
        w,j=p,1
        while w<=x:
            coeff=f(p,j)-f(p,j-1)
            for t in range(w,x+1):
                after[t]+=coeff*start[t//w]
            w*=p
            j+=1
        assert after==table(direct(i,p) for i in range(1,x+1))
        euler*=factor(p)
        start=after
    full=table(direct(i,x) for i in range(1,x+1))[-1]
    assert full==start[-1]-sum((1-f(p,1))*start[x//p] for p in primes if p>y)
    # Each coefficient of log(p) is checked before inserting the logarithm.
    for p in primes:
        if p<=y:
            continue
        z=(1-f(p,1))*start[x//p]/(x*euler)
        coeff=sum(direct(n,y)*((1-f(p,1))*Q(n,x))/(n*euler)
                  for n in range(1,y+1) if n*p<=x)
        assert z==coeff
    return len(primes)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    tests=list(product((2,3,4,8,9,16,24,25,26,48,49,50,99,100,101,120,121,122,168,169,170,255,256,257),range(5)))
    print("Cases",len(tests))
    print("Prime labels including the small primes",sum(verify(x,m) for x,m in tests))
    print("Prime-power recursions, large primes and kernel coefficients verified")
