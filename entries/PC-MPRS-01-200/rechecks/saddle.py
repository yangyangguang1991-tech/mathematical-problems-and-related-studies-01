"""Rational enclosures at slope two. Python 3.11+, with assertions enabled."""
from fractions import Fraction as F
from math import isqrt

S = 10**32


class Box:
    """Closed interval with outward rounding to a fixed decimal grid."""
    def __init__(self, low, high=None):
        if high is None:
            high = low
        self.l = F((S*low)//1, S)
        self.h = F(-((-S*high)//1), S)
        assert self.l <= self.h

    def __add__(self, other):
        return Box(self.l + other.l, self.h + other.h)

    def __neg__(self):
        return Box(-self.h, -self.l)

    def __sub__(self, other):
        return self + (-other)

    def __mul__(self, other):
        vals = [x*y for x in (self.l, self.h) for y in (other.l, other.h)]
        return Box(min(vals), max(vals))

    def __truediv__(self, other):
        assert other.l > 0
        return self * Box(1/other.h, 1/other.l)

    def root(self):
        return Box(F(isqrt(int(self.l*S*S)), S), F(isqrt(int(self.h*S*S))+1, S))

    def show(self, name, digits=13):
        def fmt(a):
            return str(a//10**digits) + '.' + str(a%10**digits).zfill(digits)
        print(name, fmt((self.l*10**digits)//1), fmt(-((-self.h*10**digits)//1)))

    def inside(self, lo, hi):
        assert F(lo) < self.l <= self.h < F(hi)


one = Box(1)


def polylog(x, r):
    # Li_r(x), with the geometric majorant for the omitted terms.
    y = Box(0)
    for j in range(360, 0, -1):
        y = (y + Box(F(1, j**r))) * x
    b = max(abs(x.l), abs(x.h))
    assert b < F(83,100)
    err = F(83,100)**361 / (1-F(83,100))
    return y + Box(-err, err)


def atan_inv(k):
    # Consecutive alternating partial sums enclose atan(1/k).
    a = sum(F((-1)**j, (2*j+1)*k**(2*j+1)) for j in range(32))
    return Box(a, a+F(1,65*k**65))


def derivative(u):
    b = one/u - u
    return -((one/u+u)/b)*polylog(-b,1)-polylog(u,1)


def main():
    lo, hi = F('0.820255875349480'), F('0.820255875349481')
    assert derivative(Box(lo)).l > 0 and derivative(Box(hi)).h < 0
    u = Box(lo,hi)
    b, a = one/u-u, one/u+u
    j = polylog(u,2)-polylog(-b,2)
    w = (one-(a/b)*(a/b))*(-polylog(-b,1))+a*a/(b*(one+b))+u/(one-u)
    b0 = (one+b)/(one-u)
    pi = Box(16)*atan_inv(5)-Box(4)*atan_inv(239)
    beta = Box(2)*j.root()
    c = j.root()/(Box(2)*pi*(Box(2)*w*b0).root()*(one-u))
    u.inside('0.820255875345', '0.820255875355')
    beta.inside('2.434116254165', '2.434116254175')
    c.inside('0.144398843045', '0.144398843055')
    for name,v in [('u',u), ('J',j), ('W',w), ('beta',beta), ('C',c)]:
        v.show(name)


if __name__ == '__main__':
    main()
