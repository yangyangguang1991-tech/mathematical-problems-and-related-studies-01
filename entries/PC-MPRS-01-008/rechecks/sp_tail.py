"""Rational verification of the stated large sieve bounds and integrated tail."""
from fractions import Fraction as F
from math import gcd, prod, isqrt
from functools import lru_cache

if not __debug__:
    raise SystemExit("Enable Python assertions.")
P, D, R = 210, 10**12, 1<<20
small=(2,3,5,7)
rho=F(8,35)
eta={2:18,6:21,10:21,14:21,30:24,42:24,70:24,210:28}
X=1<<37
q=isqrt(X)
assert q==370727 and X>608**4

def up(a,b):
    return -((-a)//b)

@lru_cache(None)
def logunit(i):
    # Lower endpoint. Omitted tail < 3 / 3^29 < 1 / D.
    assert 2048<=i<=4096
    y=F(i-2048,i+2048)
    s=2*sum((y**k)/k for k in range(1,29,2))
    return s.numerator*D//s.denominator
def bounds(a,b=1):
    assert a>=b>=1
    h=a.bit_length()-b.bit_length()
    if a<(b<<h):
        h-=1
    base=b<<h
    i,j=divmod(a*2048,base)
    lo=h*logunit(4096)+logunit(i)
    hi=h*logunit(4096)+logunit(i+int(j!=0))+2*(h+1)
    return lo,hi
def hi(n): return F(bounds(n)[1],D)
def lo(n): return F(bounds(n)[0],D)

def harmonic():
    lower=0
    for n in range(1,16*P+1):
        if gcd(n,P)==1:
            lower+=D//n
        assert F(lower,D)>=rho*(hi(n+1)+F(197+49*(n>=32),100))
    assert F(lower,D)>=rho*(hi(17*P)+F(246,100))
    print("Coprime harmonic steps and extension verified",16*P)

spf=[0]*(R+1)
for j in range(2,isqrt(R)+1):
    if not spf[j]:
        for k in range(j*j,R+1,j):
            if not spf[k]:
                spf[k]=j
def factors(r):
    while r>1:
        p=spf[r] or r
        yield p
        r//=p

def base(a):
    return prod(F((p-1)**2,p*(p-(2 if a%p else 1))) for p in small)
def lower():
    for a,e in eta.items():
        E=F(e,10)
        weight=base(a)
        total=0
        for i in range(1,32*P):
            ps=list(factors(i))
            if len(set(ps))==len(ps):
                value=prod((F(2,p-2) if a%p else F(1,p-1) for p in ps),start=F(1))
                total+=D*value.numerator//value.denominator
            if i>=8:
                assert 2*F(total,D)>=weight*(hi(i+1)+E)**2
        f={p:F(2 if a%p else 1,p) for p in small}
        c,b=F(246,100),F(49,100)
        m=sum(f[p]*hi(p) for p in small)
        v=sum(f[p]*(1-f[p])*lo(p)**2 for p in small)
        t=2*c-m
        assert t>E
        gap=2*(t-E)*lo(32*P)+t*t-E*E+v-2*c*c-2*b*b-4*b*hi(32)
        assert gap>F(64,100)
        print("Local factor, tenths of shift, lower margin in thousandths",a,str(weight),e,int(1000*gap))

def finite():
    weights={a:1/base(a) for a in eta}
    total=[0,0,0,0]
    for r in range(6,R+1,2):
        ps=set(factors(r))
        k=2**len(ps)-2
        if not k:
            continue
        a=gcd(r,P)
        num,den=weights[a].as_integer_ratio()
        for p in ps:
            if p>7:
                num*=p-1
                den*=p-2
        u=max(q,32*r)
        v=max(q,r)
        scale=bounds(u,4*r)[0]+eta[a]*(D//10)
        total[0]+=up(k*8*1089*num*D**2,1024*den*r*r*scale)
        total[1]+=up(2*k*D,r*u)
        if v<32*r:
            total[2]+=up(4*k*bounds(32*r,v)[1],r*r)
            total[3]+=up(2*k*D,v*v)
    print("Through",R,"upper numerators with denominator",D,total,sum(total))
    assert sum(total)<353*D//1000
    # Infinite tail of the r-sum.
    assert 8*F(1089,1024)*F(10,9)/(lo(8)+F(18,10))<F(5,2)
    assert F(2,32)+4*hi(32)+2<17
    # For y >= 1, sum_{n>y} tau(n)/n^2 <= 2(log y + 2)/y
    # by integrating the bound x(1 + log x) on the summatory divisor function.
    remainder=(F(5,2)*8+17)*2*(hi(R)+2)/R
    print("Upper millionths beyond the cutoff",up(10**6*remainder.numerator,remainder.denominator))
    assert remainder<F(12,10000)
    assert F(2,3)*F(609,608)*(1+F(1,X))+F(6,608)<F(69,100)
    assert F(516,1000)+F(353,1000)+F(12,10000)+8*F(69,100)/608 < F(88,100)
    print("Total strictly below 88/100")

harmonic()
lower()
finite()
