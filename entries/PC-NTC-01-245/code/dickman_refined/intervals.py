"""Directed pure-integer/standard-library certificate for both Dickman constants."""
from fractions import Fraction as F
from math import comb, factorial
import json

SCALE=10**42
def V(a,b=1):
    t=F(a,b)*SCALE
    return t.numerator//t.denominator,-((-t.numerator)//t.denominator)
def add(x,y): return x[0]+y[0],x[1]+y[1]
def neg(x): return -x[1],-x[0]
def sub(x,y): return add(x,neg(y))
def mul(x,y):
    v=[a*b for a in x for b in y];return min(v)//SCALE,-((-max(v))//SCALE)
def inv(x):
    assert x[0]>0
    return SCALE*SCALE//x[1],-((-SCALE*SCALE)//x[0])
def div(x,y): return mul(x,inv(y))
def scale(x,k): return (x[0]*k,x[1]*k) if k>=0 else neg(scale(x,-k))
def over(x,k): return x[0]//k,-((-x[1])//k)
def pad(x,t): return x[0]-t,x[1]+t
def logpos(z):
    # z in [1,2]. atanh tail at w <= 1/3 after 47 terms < 1e-44.
    w=div(sub(z,V(1)),add(z,V(1)))
    assert w[0]>=0 and w[1]<=SCALE//3+1
    ww=mul(w,w);h=w;ans=V(0)
    for k in range(47):
        ans=add(ans,over(h,2*k+1));h=mul(h,ww)
    return pad(scale(ans,2),1)
def expneg(x):
    assert -SCALE<x[0]<=x[1]<0
    y=V(1);term=V(1)
    for i in range(1,50):
        term=over(mul(term,x),i);y=add(y,term)
    return pad(y,1)
def C():
    n=128
    g=sub(V(sum(F(1,i) for i in range(1,n+1))),scale(logpos(V(2)),7))
    g=add(g,V(-F(1,2*n)+F(1,12*n*n)-F(1,120*n**4)+F(1,252*n**6)-F(1,240*n**8)))
    g=(g[0],g[1]+V(1,132*n**10)[1])
    return expneg(neg(g))

def for_daly():
    # J=log E exp((z-1)D), L is its logarithmic first-order perturbation.
    N=65
    # Each norm tail is <=2 * 4^(N+1)/(N+1)!.
    tail=2*F(4**(N+1),factorial(N+1))
    J=[];L=[]
    for k in range(5):
        j0=sum(F((-1)**(j-k)*comb(j,k),j*factorial(j)) for j in range(max(1,k),N+1))
        a=sum(F((-1)**(j-k)*comb(j,k),factorial(j)) for j in range(k,N+1))
        b=sum(F((-1)**(j-k)*comb(j,k)*(2**j-2),(j-1)*factorial(j))
              for j in range(max(k,2),N+1))
        J.append(pad(V(j0),V(tail)[1]))
        L.append(pad(V((a-int(k==1)-b)/2),V(tail)[1]))
    m=[expneg(J[0])]
    for k in range(1,5):
        v=V(0)
        for j in range(1,k+1):v=add(v,scale(mul(J[j],m[k-j]),j))
        m.append(over(v,k))
    b=[]
    for k in range(5):
        v=V(0)
        for j in range(k+1):v=add(v,mul(L[j],m[k-j]))
        b.append(v)
    assert b[0][1]<0 and b[3][0]>0 and b[4][1]<0
    tv=add(add(b[1],b[2]),b[3])
    return dict(coefficients=b,tv=tv)

def for_w1():
    beta=logpos(V(2))
    ww=[V(0)]
    for j in range(1,34):ww.append(over(sub(V((-1)**(j+1),j),ww[-1]),2))
    def upper(t):
        # I(t)=int log(1+w)/(2+w) dw; |coefficient|<=1.
        assert 0<=t[0]<=t[1] and t[1]<SCALE//16
        v=V(0)
        for j in range(33,0,-1):v=mul(t,add(v,over(ww[j],j+1)))
        I=pad(mul(t,v),V(F(2,16**35))[1])
        lt=logpos(add(V(1),t));lm=logpos(add(V(1),over(t,2)))
        B=sub(add(sub(sub(V(1,2),mul(beta,beta)),mul(beta,lm)),mul(add(V(2),beta),I)),
              over(sub(mul(add(V(1),t),lt),t),2))
        rho=add(sub(sub(V(1),beta),lm),I)
        return B,rho
    # The integration endpoint is a rational approximation, with a proven bracket.
    t0=F(617537883,10**10);unc=F(1,10**9)
    assert upper(V(t0-unc))[0][0]>0 and upper(V(t0+unc))[0][1]<0
    def lowfun(x):
        lx=logpos(add(V(1),x));n=sub(add(beta,over(x,2)),mul(add(V(1),beta),lx))
        return div(mul(n,n),sub(V(1),lx))
    def upfun(x):
        n,rho=upper(x)
        return div(mul(n,n),rho)
    def quad(fun,length,n):
        y=V(0)
        for j in range(n+1):
            w=1 if j in (0,n) else (4 if j%2 else 2)
            y=add(y,scale(fun(V(length*j/n)),w))
        y=mul(y,V(length/(3*n)))
        # Complex disks of radius 1/16 give sup |B^2/rho|<=20.
        error=length*(length/n)**4*factorial(4)*20*16**4/180
        return pad(y,V(error)[1])
    low=quad(lowfun,F(1),8192);up=quad(upfun,t0,512)
    # |B'|<2, rho>1/5 around the zero; displacement costs < 20*1e-27.
    up=pad(up,V(20*unc**3)[1])
    ans=mul(C(),add(mul(beta,beta),add(low,up)))
    return dict(root_offset=[str(t0-unc),str(t0+unc)],w1=ans)
if __name__=='__main__':
    print(json.dumps(dict(scale=SCALE,mixture=for_daly(),wasserstein=for_w1()),indent=2))
