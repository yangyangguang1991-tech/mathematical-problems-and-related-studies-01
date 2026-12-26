"""Exact certificate for a four-term exponential sum with seven real zeros.
All coordinates and error margins are integers scaled by Q. See the paper
for the disk, exponential truncation and propagation estimates.
"""
from math import factorial

if not __debug__:
    raise RuntimeError("Enable assertions.")

Q = 10**100
def c(x, y=0):
    return (x*Q, y*Q)

def center(x, y):
    return (x*(Q//10**16), y*(Q//10**16))

def add(z, w):
    return z[0]+w[0], z[1]+w[1]

def scale(z, n, d=1):
    return z[0]*n//d, z[1]*n//d

def sub(z, w):
    return z[0]-w[0], z[1]-w[1]

def mul(z, w, d=1):
    x,y = z
    u,v = w
    return ((x*u-y*v)//(Q*d), (x*v+y*u)//(Q*d))

def upper(z):
    return abs(z[0])+abs(z[1])

def lower(z):
    return max(abs(z[0]),abs(z[1]))

s = center(-6878092669074537,1516663511952960)
u = center(-16346853125352782,152201352565936)
v = center(9468760456278244,1364462159387024)
a = center(132057395066882,25274562344579303)
b = center(773099065628603,10792080187140510)
P = [3,0,-14,0,24,0,-15,0,3]

def polynomial(z, terms):
    value = (0,0)
    for j in reversed(terms):
        value = add(c(j),mul(value,z))
    return value

assert upper(s) < 9*Q//10
assert upper(polynomial(s,P)) < Q//10**14
assert lower(polynomial(s,[i*n for i,n in enumerate(P)][1:])) > 2*Q
for w in [u,v]:
    assert upper(w) < 2*Q
    assert upper(add(mul(w,sub(w,s)),sub(mul(s,s),c(2)))) < Q//10**14
    assert lower(sub(scale(w,2),s)) > 2*Q
print("Three polynomial disks checked")

# For a root w of w^2 - s w + s^2 - 2, compute the coefficient
# of w in the remainder of U_{n-1}(w/2), using integer polynomials in s.
def plus(x,y,d=1):
    z = [0]*max(len(x),len(y))
    for i,k in enumerate(x):
        z[i] += k
    for i,k in enumerate(y):
        z[i] += d*k
    while z and not z[-1]:
        z.pop()
    return z

f,g,h,j = [],[],[],[1]
for n in range(1,14):
    if n in (1,4):
        assert h == []
    if n == 13:
        assert h == [0]+P
    f,g,h,j = h,j,plus(plus([0]+h,j),f,-1),plus(plus([0,0]+h,h,-2),g,1)
    j = [-k for k in j]
print("Chebyshev remainders at 1, 4 and 13 checked")

assert 85**401*10**60 < factorial(401)
assert 2*3**85*10**55 < Q

def exp_center(z):
    assert upper(z) < 85*Q
    p = c(1)
    for k in range(400,0,-1):
        p = add(c(1),mul(p,z,k))
    return p

def hyper(z):
    e,f = exp_center(z),exp_center(scale(z,-1))
    return scale(sub(e,f),1,2),scale(add(e,f),1,2)

sa,ca = hyper(a)
sb,cb = hyper(b)
for w,sh,ch in [(u,sa,ca),(v,sb,cb)]:
    assert upper(sub(scale(ch,2),w)) < Q//10**14
    assert lower(sh) > 55*Q//100 and upper(sh) < 95*Q//100
assert 13*Q < a[0]*1000 < 14*Q and 77*Q < b[0]*1000 < 78*Q
assert upper(a)*10 < 26*Q and upper(b)*10 < 12*Q
print("The two logarithm disks and the coefficients pass")

roots = (0,1,4,13)
for n in roots:
    left = mul(mul(a,hyper(scale(a,n))[1]),sb)
    right = mul(mul(b,hyper(scale(b,n))[1]),sa)
    assert lower(sub(left,right))*100 > 34*Q
print("Derivative components exceed 0.34 at the centers")

def cover(i,d):
    # The closed interval [i/d, (i+1)/d].
    if any(256*max(abs(i-n*d),abs(i+1-n*d)) <= d for n in roots):
        return 0,1,d
    z = hyper(scale(a,2*i+1,2*d))[0]
    w = hyper(scale(b,2*i+1,2*d))[0]
    value = sub(mul(z,sb),mul(w,sa))
    if (lower(value)-Q//10**5)*2*d > 20*Q:
        return 1,0,d
    assert d < 2**23
    x,y,m = cover(2*i,2*d)
    h,k,n = cover(2*i+1,2*d)
    return x+h,y+k,max(m,n)

pieces = [cover(i,1) for i in range(30)]
print("Intervals excluded by the midpoint test",sum(x for x,y,d in pieces))
print("Intervals covered by monotonicity",sum(y for x,y,d in pieces))
print("Largest denominator of an interval endpoint",max(d for x,y,d in pieces))
print("Exactly seven simple real zeros, at 0, +/-1, +/-4, +/-13")
