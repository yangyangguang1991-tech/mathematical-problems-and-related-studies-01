"""Independent disk counts for the finite part of the odd-connectivity proof."""
from math import gcd
from functools import reduce
from fractions import Fraction as Q

def less(x, f, g):
    while g-f > 1:
        a = (g+f)//2
        if x(a):
            f = a
        else:
            g = a
    return f,g

def disk(b, k, r):
    # Scale to the unit circle. Descend by real Schur transforms.
    d = 2*b-1
    x,y = r.numerator,r.denominator
    a = [0]*(d+1)
    a[0],a[b],a[d] = y**d,(k-1)*x**b*y**(d-b),-k*x**d
    count = 0
    while len(a)>1:
        c,h = a[0],a[-1]
        assert abs(c)!=abs(h)
        if abs(c)>abs(h):
            a = [c*u-h*v for u,v in zip(a[:-1],a[::-1])]
        else:
            a = [h*u-c*v for u,v in zip(a[1:],a[-2::-1])]
            count += 1
        z = reduce(gcd,a)
        assert z
        a = [i//z for i in a]
    return count

def weight(b,k,r):
    f = lambda j:r**j/(1+r**j)
    return max((k+1)*f(b),f(b-1)+(k-1)*f(b)+f(b+1),f(b-2)+k*f(b+1))

def sector(k):
    # Fresh dyadic bounds, independent of the supplied decimal witnesses.
    N = 2**36
    _,high = less(lambda i:k*i**3<N**3,0,N)
    R = Q(high,N)
    low,_ = less(lambda i:k*i**3*(1+R**2)<N**3,0,N)
    v = Q(low,N)
    assert k*R**3 >= 1 and k*v**3*(1+R**2) <= 1
    for D in range(1,k):
        if D**3 >= k:
            break
        t = k-D
        g = R**3
        m = (1+g)/(1-R**4)
        a = R*m
        b = Q(2,3*t)/v*((1+g)/(1-R**2))**2+Q(4*D,3*t)*R*m**2
        p = a*a+b*b+g*g+2*a*b*g
        assert p < 1
        print("sector",k,D,"upper bound in millionths",(10**6*p).__ceil__())

def main():
    N = 2**33
    direct = angular = 0
    for b in range(3,16):
        stop = {3:15,4:39}.get(b,7)
        for k in range(2,stop+1):
            if b==3 and k>=8:
                sector(k)
                angular += 1
            else:
                a,_ = less(lambda i:weight(b,k,Q(i,N))<1,0,N)
                r = Q(a,N)
                assert 0<r<1 and weight(b,k,r)<1
                z = disk(b,k,r)
                assert z >= 2
                print("disk",b,k,r,z)
                direct += 1
    assert (direct,angular)==(110,8)
    print("direct",direct,"angular",angular)

if __name__ == "__main__":
    main()
