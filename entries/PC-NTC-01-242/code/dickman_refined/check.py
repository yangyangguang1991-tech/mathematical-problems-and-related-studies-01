"""Independent finite distributions vs. the three predicted errors. Decimal diagnostics, not the proof."""
from decimal import Decimal as D, getcontext, ROUND_FLOOR
from pathlib import Path
import json,sys
getcontext().prec=48
root=Path(__file__).resolve().parent
old=json.loads((root/'basis/certificate.json').read_text('utf-8'))
g=D(old['gamma_floor'])/old['scale']
b=D(2).ln()
c=(-g).exp()
pi=D("3.1415926535897932384626433832795028841971693993751")
e0=b-D('.5')
A=(c/2).sqrt()
BB=3*D(3).ln()-4*b-D('.5')
CC=22*b-27*D(3).ln()/2-D('.375')
e=(b*b-b-BB)/2
f=b/3+BB/2+CC/3-b*(b+BB)/2+b**3/6
def rootof(func,l,r):
    for _ in range(152):
        u=(l+r)/2
        if func(u)>0:r=u
        else:l=u
    return (l+r)/2
r=rootof(lambda x:-e0-(x/2-D('1.5')-b)*(x-1).ln(),D(2),D(3))
a=rootof(lambda x:x*x.ln()-1,D(1),D(2))
def floor(u):return int(u.to_integral_value(rounding=ROUND_FLOOR))
def frac(u):return u-floor(u)
def B2(u):return frac(u)**2-frac(u)+1/D(6)
def J(t):
    v=t
    coef=D(0)
    res=D(0)
    for j in range(1,106):
        v*=t
        coef=coef/2+D(1)/(2*j)
        res+=(-1)**(j+1)*v*coef/(j+1)
    return res
t=r-2
I=(b+D('.5'))*b-D('.5')+e0*(1+t/2).ln()+((1+t)*(1+t).ln()-t)/2-(2+e0)*J(t)
S=D(67832089)/76744800+7*c/2
CV=S+c*(2*I-e0)
CW=S+c*(1+2*b*b-b)
L=(r-1).ln()
kp=1/(r*(r-1))-L/r**2
B1=5*r/24-D(7)/6+(D(7)/6+b/2)/r+(r/12-(1+b)/2+(2+9*b)/(6*r))*L+e*(L-1)/r
B1p=D(5)/24-(D(7)/6+b/2)/r**2+(D(1)/12-(2+9*b)/(6*r*r))*L+(r/12-(1+b)/2+(2+9*b)/(6*r))/(r-1)+e*(kp+1/r**2)
B22=(3*r-12-7*b)/24+(3+16*b)/(24*(r-1))-(1+13*b)/(12*r*(r-1))+(5+17*b)/(12*r*r)+(-(1+b)/12+(1+13*b)/(12*r*r))*L+e*(1/(2*(r-1))-2*kp)-f*(1/r**2+kp)
Kp=(L/2+(r/2-D('1.5')-b)/(r-1))/r
Dv=-1+c/12+2*c*B1
Ev=g-3+2*c*B22-c*B1p**2/Kp
shift=-B1p/Kp
Dw=c*(-b*b/2-11*b/12+3*D(3).ln()/2+3*g/4-D(17)/4)
v=pi/(2*D(3).sqrt())
gr=(v.exp()+(-v).exp())/(2*D(3).sqrt())
gi=-(v.exp()-(-v).exp())/2
G2=gr*gr+gi*gi
R=[6*gr,-3*gr-3*D(3).sqrt()*gi,-3*gr+3*D(3).sqrt()*gi]
def phase(q):return 6*sum(B2((q-j-s/2)/6) for j,s in zip([1,3,5],R))
P=(a+1)/(2*a*a)
CY=c*(2*a*a-3*a+2)/(2*a)
DY=-c*(2*a*a-5*a+4)/(12*a)
EY=-c*(a-1)*(a+2)*(3*a*a-9*a-10)/(288*a*a*(a+1))
shiftY=(a-1)*(3*a+2)/(12*(a+1))
def predicted(n):
    n=D(n)
    X=n.sqrt()/A
    Y=X.ln()+g
    z=frac(n*a+shiftY)
    A1=Ev-D(-1)**int(n)/2+c*Kp*(frac(n*r+shift+D('.5'))-D('.5'))**2
    A2=D(5)*A/12+2*A**3*(2*Y-D(25)/6+pi*pi/3+9*G2/4-phase(X+4-Y))
    A3=EY+c*P*z*(1-z)
    V=CV+Dv/n+(n.ln()+A1)/n**2
    W=CW-2*A/n.sqrt()+(c*n.ln()/4+Dw)/n+A2/n**2/n.sqrt()*n
    T=CY+DY/n+A3/n**2
    return (V,W,T),(A1,A2,A3)
def diagnostics():
    return {k:format(globals()[k],'.28f') for k in 'c b e f r a CV Dv Ev shift B1 B1p B22 Kp CW Dw CY DY EY shiftY P gr gi'.split()}
def trial(n,U=28):
    m=U*n
    T=10**46
    bern=[0, T]+[0]*(m-1)
    for j in range(2,n+1):
        for i in range(min(m,j*(j+1)//2),j-1,-1):
            bern[i]+=bern[i-j]//(j-1)
    # scaled Poisson probabilities, independent sliding-sum recurrence.
    hn=sum(1/D(j) for j in range(1,n+1))
    p=[n*(-hn).exp()]
    acc=p[0]
    for k in range(1,m+1):
        p.append(acc/k)
        acc+=p[k]
        if k>=n:acc-=p[k-n]
    # Taylor coefficients of rho(k-x) on 0 <= x <= 1, integrating the delay equation.
    vals=[D(1)]*(n+1)
    deg=122
    q=[D(1)]+[D(0)]*deg
    for k in range(2,U+1):
        a0=q[0];v=D(0);new=[D(0)]
        for j in range(deg):
            v=(v+q[j])/k
            new.append(v/(j+1))
        new[0]=a0-sum(new)
        q=new
        for j in range(n-1,-1,-1):
            x=D(j)/n
            z=D(0)
            for co in reversed(q):z=z*x+co
            vals.append(z)
    assert len(vals)==m+1 and abs(sum(p)-n)<D('1e-33')
    sc=[D(k)/T for k in bern]
    assert abs(sum(sc)-n)<D('1e-32')
    V=W=Y=D(0)
    pos=[]
    for j,(x,y,z) in enumerate(zip(sc,p,vals)):
        d=c*z
        V+=abs(x-d);W+=abs(x-y);Y+=abs(y-d)
        if j>n and x>d and j<3*n:pos.append(j)
    pred,terms=predicted(n)
    arr=[V,W,Y]
    def fmt(a):return [format(z,'.17f') for z in a]
    return dict(n=n,last_positive=max(pos),rounded_prediction=floor(n*r+shift+D('.5')),
                scaled_actual=fmt(arr),scaled_prediction=fmt(pred),
                error_in_last_term=fmt((x-y)*q for x,y,q in zip(arr,pred,[n*n,D(n)*D(n).sqrt(),n*n])))
def run():
    return dict(constants=diagnostics(),order=['n v','n w','n z'],diagnostic_only=True,
                tests=[trial(k) for k in (32,63,128,255,512,1023)])
if __name__=='__main__':print(json.dumps(run(),indent=2))
