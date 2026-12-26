"""Rational certificate for the localized majorant in the positive deviation bound."""
from fractions import Fraction as Q
d=Q("3.562145")
c=d-Q("0.58")
a=Q("0.565")
m=Q("0.2094")
u=c/(c+Q("0.58")*a)
b=c*(1-a)/a
def polynomial(x):
    return (m-x*(m/d-a))*(c+x)*(d+x)**2-x*c*(d+x)**2+x*m*d*(c+x)
def verify():
    if not (d>c>3*m and 0<2*m<b and a>Q(1,2) and m<d*(1-a)):
        raise ValueError("parameter order")
    if not all(x*(1-x/c)>=m for x in [2*m,b]):
        raise ValueError("concavity")
    if 1-a+m*(u-1/d)>=a:
        raise ValueError("integrated bound")
    x0=Q("1.14")
    p=[polynomial(x0+i) for i in range(5)]
    # Forward differences give Newton coefficients at x0.
    delta=[]
    while p:
        delta.append(p[0])
        p=[v-w for w,v in zip(p,p[1:])]
    coeff=[Q(0)]*5
    basis=[Q(1)]
    for i,value in enumerate(delta):
        for j,r in enumerate(basis):
            coeff[j]+=value*r
        basis=[(v-i*w)/(i+1) for v,w in zip([Q(0)]+basis,basis+[Q(0)])]
    a0,a1,a2,a3,a4=coeff
    print("u =",u)
    print("slack =",2*a-1-m*(u-1/d))
    for i,c0 in enumerate(coeff):
        print("coefficient",i,c0)
    print("quadratic lower coefficient",a2-x0*a3)
    if not(a0>Q("0.019") and abs(a1)<Q("0.04") and a3>0 and a4>0 and a2>x0*a3+5 and 4*a0*(a2-x0*a3)>a1*a1):
        raise ArithmeticError("quadratic lower bound")
    print("Positive for every real x >= 0")
def gamma_bound():
    from math import factorial
    n=64
    h=sum(Q(1,i) for i in range(1,n+1))
    lo=2*sum(Q(1,(2*i+1)*3**(2*i+1)) for i in range(18))
    hi=lo+Q(2,37*3**37)*Q(9,8)
    x=h-6*hi-Q(1,2*n)
    y=h-6*lo-Q(1,2*n)+Q(1,12*n*n)
    p=lambda z:sum(z**i/factorial(i) for i in range(19))
    if not(0<x<y<1 and p(x)>Q("1.78") and p(y)+y**19/(factorial(19)*(1-y/20))<d/2):
        raise ArithmeticError("Euler constant bounds")
    print("Euler constant exponential bounds verified")

def gain():
    # A dictionary maps (power of theta, power of the normalized budget) to a coefficient.
    def mul(A,B):
        C={}
        for (i,j),x in A.items():
            for (k,l),y in B.items():
                C[i+k,j+l]=C.get((i+k,j+l),0)+x*y
        return C
    base={(0,0):Q(1),(1,1):Q(1),(2,1):-Q(1,2),(2,2):Q(1,2),(3,2):-Q(1,2),(4,2):Q(1,8)}
    low=base.copy()
    for i in (1,2):
        low[i,1]-=Q("1.782")
    high=mul(mul(base,{(0,0):1,(1,0):-1}),{(0,0):1,(1,1):Q(1,4)})
    coeff=[Q(0)]*4
    r=Q("0.42")
    for poly,x,y in [(low,Q(0),r),(high,r,Q(1))]:
        for (i,j),z in poly.items():
            coeff[j]+=z*(y**(i+1)-x**(i+1))/(i+1)
    A,B,C,D=coeff
    print("Integrated coefficients",*coeff)
    if not(A==Q("0.5882") and B>-Q("0.030") and C>Q("0.034") and D>0 and
           (Q("0.5882")-Q("0.58"))*4*Q("0.034")>Q("0.030")**2):
        raise ArithmeticError("Cumulative mass gain")
    print("Cumulative mass gain verified")

if __name__=="__main__":
    gamma_bound()
    gain()
    verify()