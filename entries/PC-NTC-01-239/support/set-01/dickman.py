"""Certified Dickman integral and the derived logarithmic exponent.
Use exact fractions for the Dickman constant in the range of Svinin's function.
"""
from fractions import Fraction as F
from math import factorial
import json

def ceil_div(x,y):
    return -((-x)//y)

def bcoef(a,m,upper):
    # Coefficients of P(t)/(m+1-t) on the grid 1/Q.
    op=ceil_div if upper else int.__floordiv__
    b=[]
    v=0
    for c in a:
        v=op(c+v,m+1)
        b.append(v)
    return b

def series(M=42,N=320,scale=80):
    Q=10**scale
    rem=ceil_div(5*Q*2**(N+1),3**(N+1))
    rem_integral=ceil_div(10*Q*2**(N+1),3**(N+1))
    lo=[Q]+[0]*N
    hi=lo[:]
    L=U=0
    parts=[]
    for m in range(1,M+1):
        # R_m(t)=rho(m+1-t). R_m'(t)=R_(m-1)(t)/(m+1-t).
        l=[c//j for j,c in enumerate(bcoef(lo,m,False)[:N],1)]
        u=[ceil_div(c,j) for j,c in enumerate(bcoef(hi,m,True)[:N],1)]
        lo=[max(0,lo[0]-sum(u)-rem)]+l
        hi=[min(Q,hi[0]-sum(l))]+u
        assert len(lo)==len(hi)==N+1 and all(0<=x<=y for x,y in zip(lo,hi))
        a=sum(c//j for j,c in enumerate(bcoef(lo,m,False),1))
        b=sum(ceil_div(c,j) for j,c in enumerate(bcoef(hi,m,True),1))+rem_integral
        L+=a
        U+=b
        parts.append([m,a,b])
    U+=ceil_div(2*Q,factorial(M+1))
    assert 0<L<U<Q
    return Q,L,U,parts

def exp_neg(t,steps,upper,scale):
    # Partial alternating sums, even truncation from above and odd from below.
    assert 0<t<scale and (steps%2==0)==upper
    term_lo=term_hi=scale
    a=b=scale
    for j in range(1,steps+1):
        term_lo=term_lo*t//(scale*j)
        term_hi=ceil_div(term_hi*t,scale*j)
        if j%2: a-=term_hi; b-=term_lo
        else: a+=term_lo; b+=term_hi
    return b if upper else a

def certificate():
    Q,L,U,parts=series()
    lo=exp_neg(U,63,False,Q)
    hi=exp_neg(L,64,True,Q)
    def bounds(a,b):
        digits=44
        z=10**digits
        lower=a*z//Q
        upper=ceil_div(b*z,Q)
        assert 0<lower<upper<z and upper-lower==1
        return ['0.'+str(t).zfill(digits) for t in (lower,upper)]
    c,b,d=bounds(L,U),bounds(lo,hi),bounds(Q-hi,Q-lo)
    q,l,u,_=series(45,365,86)
    assert F(L,Q)<=F(l,q)<=F(u,q)<=F(U,Q)
    return dict(C=c,beta=b,exponent=d,unit_denominator=str(Q),blocks=parts,
                max_m=42,degree=320,overlap_check=[45,365,86])

if __name__=='__main__':print(json.dumps(certificate(),indent=2))
