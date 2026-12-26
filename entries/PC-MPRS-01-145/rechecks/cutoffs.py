"""Rational arithmetic for extremal logarithmic measures. Run without -O."""
from fractions import Fraction as Q
from math import prod

def logbounds(x):
    y=(x-1)/(x+1)
    assert isinstance(y,Q) and 0<y<1
    z=y*y
    v=2*sum(y*z**i/(2*i+1) for i in range(12))
    return v,v+2*y*z**12/(25*(1-z))

def plateau():
    T=Q(1,3)
    A=Q(1,21)
    f=lambda x:1/x-1/(1-x)
    w=lambda y:f(T+y)-f(T-y/2)/2
    h=lambda y:(T+y)**-2+(2*T-y)**-2+(T-y/2)**-2/4+(2*T+y/2)**-2/4
    hp=lambda y:-2*(T+y)**-3+2*(2*T-y)**-3+(T-y/2)**-3/4-(2*T+y/2)**-3/4
    assert hp(A)<0 and h(A)>Q(63,5) and h(A/2)>Q(66,5)
    assert w(A)==Q(357,3016)
    a=T-A
    assert 2/a-1/(1-a)-2/(1-2*a)==Q(14,15)
    assert 2/a**2+1/(1-a)**2+4/(1-2*a)**2>48
    assert 4/a**3-16/(1-2*a)**3<0
    lo,hi=Q(3,5),Q(19,25)
    nu=min(Q(1,8)+(1-s)*(3*s-1)/8 for s in (lo,hi))
    assert nu==Q(817,5000)
    J=lambda s:Q(7,32)*max(0,Q(14,15)-Q(16,7)*(1-s))**2
    gaps=[w(A)/2+17*nu*A-J(1),w(A)/2+17*A/8-J(1)+J(hi)-J(lo)]
    assert gaps==[Q(214943,237510000),Q(504479,237510000)]
    assert min(gaps)>Q(9,10000)
    c=Q(9,4)
    assert Q(7,6)**3<c
    assert (3*Q(7,20)*Q(13,20)/(2*a))**3<c
    assert (Q(3,8)/a)**20<c**7
    assert Q(343,324)**14<c
    assert (Q(45,28)*Q(343,324))**3<c**2
    print("Plateau margins",*gaps)

def quadratic(P):
    c=P(Q(0))
    a=(P(Q(1))+P(Q(-1)))/2-c
    b=P(Q(1))-c-a
    assert a>0 and b*b-4*a*c<0
    return b*b-4*a*c

def transition():
    l,r=Q(57805,10**6),Q(57806,10**6)
    T=Q(1,3)
    cubic=lambda b:-1+18*b-9*b*b-54*b**3
    ratio=lambda a:1/(18*a*a*(1-2*a)*(1-a))
    for b in (l,r,T/4,T/7):
        assert (ratio(T-b)-Q(9,4))*cubic(b)>0
        assert 81*(T-b)**2*(1-2*(T-b))*(1-T+b)-2==-3*b*cubic(b)
    assert cubic(l)<0<cubic(r)
    f=lambda x:1/x-1/(1-x)
    x=T+2*l
    assert f(T-r)<Q(9,4) and Q(2,5)<f(T+2*r)<f(x)<Q(1,2)
    assert f(T+l)<Q(19,20)
    assert l*(1/(T+2*r)**2+1/(2*T-2*l)**2)>Q(23,50)
    assert 45*l/4>Q(16,25)
    v=lambda x:3*x-Q(1,2)
    D=quadratic(lambda x:Q(39,80)+2*v(x)/5+23*v(x)**2/100-9*x/4+3*x*x/8)
    E=quadratic(lambda h:16*h*h/25-(h-Q(1,4))*(1-h))
    assert logbounds(Q(297,200))[1]<Q(2,5)
    b0,b1=logbounds(Q(4,3))
    assert Q(17,20)<3*b0<3*b1<Q(7,8)
    assert Q(2,5)+Q(80,99)*(2*T-Q(29,40))<Q(17,20)*(2*T-Q(1,4))
    assert Q(80,99)<Q(17,20)
    for h in (Q(0),Q(1),Q(-1)):
        R=3*h+h*h/4
        ms=[3*h-1,h+Q(1,2),h,4*h/3,5*h/3-Q(1,6)]
        ds=[(4*h-3)*(5*h-6)/8,(4*h-3)*(h+3)/8,5*h/8+h*h/2,
            h*(25*h-6)/36,(68*h*h-49*h+17)/72]
        for i,(m,expected) in enumerate(zip(ms,ds)):
            correction=0 if i in (2,3) else (m-Q(1,2))/4
            assert R-19*m/8+m*m/4+correction==expected
    quadratic(lambda h:68*h*h-49*h+17)
    print("Sparse and dense discriminants",D,E)
    print("Root bracket and all five polynomial comparisons verified")

def pairs():
    samples=0
    for d in range(3,62):
        for i in range(d//3+1,(d+1)//2):
            for j in range(2*d//3+1,d+1):
                b,c=Q(i,d),Q(j,d)
                U,V=3*b*3*c/2,2*c
                qU,qV=3*b+3*c/2-2,2*c-1
                assert U/V==9*b/4 and qU-qV==3*b-1-c/2
                assert (U>V and qU<qV)==(Q(4,9)<b<(2+c)/6)
                assert c/(1-b)-1<qV
                samples+=1
    assert Q(9,4)*Q(5,11)==Q(45,44)
    assert 1+Q(9,22)-3*Q(5,11)==Q(1,22)
    print("Two-endpoint comparisons",samples)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    plateau()
    transition()
    pairs()
