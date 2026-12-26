"""Additional rigorous enclosures. Fixed-point operations use outward rounding, entirely integer/rational."""
from fractions import Fraction as F
import intervals as w
from pathlib import Path
import json
root=Path(__file__).resolve().parent
S=w.SCALE
class I:
    def __init__(self,x):
        self.v=x.v if isinstance(x,I) else x if isinstance(x,tuple) else w.V(x)
    def __add__(self,b):return I(w.add(self.v,I(b).v))
    __radd__=__add__
    def __neg__(self):return I(w.neg(self.v))
    def __sub__(self,b):return self+(-I(b))
    def __rsub__(self,b):return -self+b
    def __mul__(self,b):return I(w.mul(self.v,I(b).v))
    __rmul__=__mul__
    def __truediv__(self,b):
        d=I(b)
        if d.v[1]<0:return (-self)/(-d)
        return I(w.div(self.v,d.v))
    def __rtruediv__(self,b):return I(b)/self
    def __pow__(self,n):
        assert type(n)==int and n>=0
        return I(1) if n==0 else self*(self**(n-1))
    def log(self):
        assert S<=self.v[0]<=self.v[1]<=2*S
        return I(w.logpos(self.v))
def cert():
    import certificate
    _, gam0, c0, scale = certificate.constants()
    old=dict(gamma_floor=gam0, c_floor=c0, scale=scale)
    def get(key):
        u=old[key];m=old['scale']
        return I((w.V(F(u,m))[0],w.V(F(u+1,m))[1]))
    c=get('c_floor');gam=get('gamma_floor')
    beta=I(2).log();ell=beta-F(1,2);log3=beta+I(F(3,2)).log()
    def bracket(v,fn):
        u=F(v);dx=F(1,10**26)
        assert fn(I(u-dx)).v[1]<0<fn(I(u+dx)).v[0]
        return I((w.V(u-dx)[0],w.V(u+dx)[1]))
    r=bracket('2.1925436416878168060769554101',lambda r:(beta+F(3,2)-r/2)*(r-1).log()-ell)
    a=bracket('1.7632228343518967102252017770',lambda a:a*a.log()-1)
    B=3*log3-4*beta-F(1,2);C=22*beta-27*log3/2-F(3,8)
    e=(beta**2-beta-B)/2;f=beta/3+B/2+C/3-beta*(beta+B)/2+beta**3/6
    L=(r-1).log();kp=1/(r*(r-1))-L/r**2
    Kp=(L/2+(r/2-2-ell)/(r-1))/r
    b1=5*r/24-F(7,6)+(F(7,6)+beta/2)/r+(r/12-(1+beta)/2+(2+9*beta)/(6*r))*L+e*(L-1)/r
    b1p=F(5,24)-(F(7,6)+beta/2)/r**2+(F(1,12)-(2+9*beta)/(6*r*r))*L+(r/12-(1+beta)/2+(2+9*beta)/(6*r))/(r-1)+e*(kp+1/r**2)
    b2=(3*r-12-7*beta)/24+(3+16*beta)/(24*(r-1))-(1+13*beta)/(12*r*(r-1))+(5+17*beta)/(12*r*r)+(-(1+beta)/12+(1+13*beta)/(12*r*r))*L+e*(1/(2*(r-1))-2*kp)-f*(1/r**2+kp)
    Dv=-1+c/12+2*c*b1
    Ev=gam-3+2*c*b2-c*b1p**2/Kp
    tau=-b1p/Kp
    Dw=c*(-beta**2/2-11*beta/12+3*log3/2+3*gam/4-F(17,4))
    cY0=c*(2*a*a-3*a+2)/(2*a)
    cY1=-c*(2*a*a-5*a+4)/(12*a)
    cY2=-c*(a-1)*(a+2)*(3*a*a-9*a-10)/(288*a*a*(a+1))
    sigma=(a-1)*(3*a+2)/(12*(a+1))
    # For the smooth constrained distance integrate Q and uQ on [0,b+2].
    # Q(1+t)=-ell-t/2+(beta+1/2)log(1+t), 0<=t<=1.
    M0=-2*ell-F(1,4)+(beta+F(1,2))*(2*beta-1)
    M1=-2*ell-F(5,12)+(beta+F(1,2))*(2*beta-F(3,4))
    # Q(2+t) has derivative (ell + (1+t/2-2-ell) log(1+t))/(2+t).
    # Coefficients of log(1+t)/(2+t) have modulus <=1 by recurrence.
    # Thus all coefficients of Q have modulus <4. Integrated tails below
    # are bounded by 12*(.54)^181/(1-.54) < 1e-45, pad by 1e-42.
    assert 12*F(54,100)**181/(1-F(54,100))<F(1,10**45)
    coef=[beta*ell];v=I(0)
    for k in range(180):
        logk=F((-1)**(k+1),k) if k else F(0)
        v=(logk-v)/2
        coef.append((ell*F((-1)**k,2**(k+1))+logk/2-(2+ell)*v)/(k+1))
    def moments(t):
        assert 0<t.v[0]<=t.v[1]<54*S//100
        m0,m1,p=M0,M1,t
        for j,q in enumerate(coef):
            u=q*p/(j+1)
            m0+=u;m1+=2*u+q*p*t/(j+2);p*=t
        return I(w.pad(m0.v,1)),I(w.pad(m1.v,1))
    u=F('0.53004674949709151768436');dx=F(1,10**21)
    lo=I(u-dx);hi=I(u+dx)
    assert (moments(lo)[0]+ell*lo).v[1]<0<(moments(hi)[0]+ell*hi).v[0]
    b=I((lo.v[0],hi.v[1]))
    m0,m1=moments(b)
    smooth=c*(m1-(b+2)*m0-ell*b*b/2)
    vals={key:value.v for key,value in locals().items() if key in 'a r Kp Dv Ev tau Dw cY0 cY1 cY2 sigma b smooth'.split()}
    assert len(vals)==13
    for name,(l,h) in vals.items():
        assert l<=h and (h-l)*10**19<S,name
    return dict(scale=S,enclosures=vals)
if __name__=='__main__':print(json.dumps(cert(),indent=2))
