"""Outward-rounded enclosures. All integer endpoints use the same scale."""
from fractions import Fraction
from math import isqrt

S = 10**170
N = 160

def atan(k):
    f = sum((Fraction((-1)**j,(2*j+1)*k**(2*j+1)) for j in range(140)),Fraction())
    return f,f+Fraction(1,281*k**281)

def ceil(a,b):
    return -(-a//b)

def nomes():
    x,y = atan(5)
    u,v = atan(239)
    a,b = 16*x-4*v,16*y-4*u
    L,R = int(a*S),int(b*S)+1
    assert 3*S<L<R<4*S
    # Sum positive exponential terms at pi/4. Bound the tail geometrically.
    lo=hi=w=z=S
    for i in range(1,154):
        w=w*L//(4*S*i)
        z=ceil(z*R,4*S*i)
        lo+=w
        hi+=z
    hi+=ceil(2*z,154)
    return S**5//hi**4,ceil(S**5,lo**4)

def enclose(c,tail=1):
    a=b=0
    for t in reversed(c):
        a=S*t+a*L//S
        b=S*t+ceil(b*R,S)
    return a,b+ceil(2*tail*S,10**(N+1))

def root(n,k):
    lo,hi=0,1
    while hi**k<=n:
        hi*=2
    while lo+1<hi:
        h=(lo+hi)//2
        if h**k<=n:
            lo=h
        else:
            hi=h
    return lo

def show(name,prod,rad):
    assert max(prod[0],rad[0])<=min(prod[1],rad[1])
    u=min(prod[0],rad[0])//10**50
    assert u==max(prod[1],rad[1])//10**50
    print(name,str(u)[0]+"."+str(u)[1:])

L,R=nomes()
assert 0<L<R<S//20
# The three counts are bounded by sum_{i<=n} p(i) <= 2^n.
p=[1]+[0]*N
d=p[:]
b=p[:]
for j in range(1,N+1):
    for i in range(j,N+1):
        p[i]+=p[i-j]
        if j%8:
            b[i]+=b[i-j]
    for i in range(N,j-1,-1):
        d[i]+=d[i-j]
T=[j*(j+1)//2 for j in range(N+1)]
g=[sum(p[n-4*j] for j in T if 4*j<=n) for n in range(N+1)]
h=[sum(d[n-j] for j in T if j<=n) for n in range(N+1)]
X,Y,Z=map(enclose,(b,g,h))
a=isqrt(2*S*S)
# X^24 q^7=(3 sqrt(2)-4)^3/2^24.
def rx(t,u):
    return root((3*t-4*S)**3*S**28//(2**24*u**7),24)
show("A388933",X,(rx(a,R),rx(a+1,L)+1))
# Y/X^2 = sqrt(2) q^(1/8).
def ry(t,u):
    return root(t**16*16*u//S**9,8)
show("A388800",Y,(ry(X[0],L),ry(X[1],R)+1))
# Z^12 q^2 = theta_3(i)^12/2^9.
t=[0]*(N+1)
for i in range(isqrt(N)+1):
    t[i*i]=2 if i else 1
v,w=enclose(t,2)
def rz(t,u):
    return root(t**12*S**2//(2**9*u**2),12)
show("A388471",Z,(rz(v,R),rz(w,L)+1))
