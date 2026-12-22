"""Five ordered points and the fraction of conjugates outside the unit circle.
Run normally for exact verification, or with --generate to construct certificates.
Python standard library, no packages. All verification uses integers.
"""
from math import gcd,isqrt,factorial
from fractions import Fraction
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Assertions are required.")
here=Path(__file__).resolve().parent
Q=1<<200; Y=10**29; H=10**44; N=2**33
cert=here/'brackets.tsv'
def floorroot(n,q):
    z=1<<((n.bit_length()+q-1)//q)
    lo=0
    while z>lo+1:
        m=(z+lo)//2
        if m**q<=n:lo=m
        else:z=m
    while z**q>n:z-=1
    while (z+1)**q<=n:z+=1
    return z
def candidates(p=3,q=4,M=0):
    if not M:M=floorroot(4**q*82**p//25**p,q-p)
    for d in range(1,M+1,2):
        if (d+4)**(q-p)*d**p*25**p>4**q*82**p:break
        for c in range(d+4,M+1,4):
            if gcd(c,d)!=1:continue
            K=floorroot(4**q*(c*82)**p//(d*25)**p,q)
            if c>K or c>=1024*d:break
            for a in range(5,K+1,2):
                z=gcd(a,c)
                # a/b=r, c/d=t, numerator of s = b*c/( (a,c)(b,d) )
                for b in range(max(1,isqrt(a*a*d//c)+1)+((a-max(1,isqrt(a*a*d//c)+1))%4),min(a,K*z*d//c+1),4):
                    if gcd(a,b)!=1:continue
                    S=b*c//(z*gcd(b,d))
                    if S>K or b*b*c<=a*a*d:continue
                    v=b*(c-d);u=a*(c-d)
                    AA=v//gcd(v,d*(a-b));BB=u//gcd(u,c*(a-b))
                    if max(AA,BB)>K:continue
                    # first 4 omit right endpoint: BB; last 4 omit left endpoint: AA
                    if max(a,BB)**(2*q)*(25*25*d*b)**p>16**q*(82*82*c*a)**p:continue
                    if max(S,AA)**(2*q)*(25*25*d*d*a)**p>16**q*(82*82*c*c*b)**p:continue
                    yield a,b,c,d,max(AA,BB,a,c,S)

def cosh_interval(n,d):
    # cosh(n/d) in [lo/Q,hi/Q].
    assert 0<=n<=16*d
    n=n*n;d=d*d*1024
    v=w=Q
    for k in range(1,32):
        v=v*n//(d*(2*k)*(2*k-1))
        w+=v
    lo,hi=w,w+70
    for k in range(5):
        lo,hi=2*lo*lo//Q-Q,(2*hi*hi+Q-1)//Q-Q
    return lo,hi
def signs(a,b,c,d,y,h):
    # h/H = ell*T and y/Y = A/(T-A)
    assert 0<y<Y and 0<h<=16*H
    assert a*c*y*y>b*d*Y*Y and a*y*y<b*Y*Y
    row=[]
    for p,q in [(1,1),(a,b),(c,d)]:
        M=p*y;J=q*Y
        f,g=cosh_interval(M*h,(M+J)*H)
        u,v=cosh_interval(J*h,(M+J)*H)
        row.append((f,g,u,v))
    def cmp(i,j,s,t):
        lo=row[j][0]*row[i][2]*t-row[i][1]*row[j][3]*s
        hi=row[j][1]*row[i][3]*t-row[i][0]*row[j][2]*s
        assert lo>0 or hi<0
        return 1 if lo>0 else -1
    return cmp(0,1,a,b),cmp(1,2,c*b,a*d)
def check(row):
    a,b,c,d,l,u,h,x,y,z,t=row
    assert l<u and signs(a,b,c,d,l,h)==(-1,1) and signs(a,b,c,d,u,h)==(1,-1)
    assert 0<y<=N and 0<t<=N and y+t>N and z*y-x*t==1
    assert x*Y<=l*y and u*t<=z*Y
def propose(a,b,c,d):
    # Floating-point and Decimal are confined to witness generation.
    import math
    from decimal import Decimal as D,getcontext
    getcontext().prec=65
    r=a/b;t=c/d
    def val(p,u):
        return math.log(math.cosh(p*u))-math.log(math.cosh((1-p)*u))
    def guess(y):
        z=[v*y/(1+v*y)for v in (1,r,t)]
        low,hi=0,16
        for _ in range(46):
            h=(low+hi)*.5
            if val(z[2],h)-val(z[0],h)<math.log(t):low=h
            else:hi=h
        return val(z[1],h)-val(z[0],h)-math.log(r), h
    l=1/math.sqrt(t);z=1/r
    for _ in range(43):
        y=(l+z)/2
        v,h=guess(y)
        if v>0:z=y
        else:l=y
    y=D(y);h=D(h)
    r=D(a)/D(b);t=D(c)/D(d)
    # Newton in y and h. Differentiate log cosh.
    def dd(i):
        v=y*i; f=v/(1+v); g=1-f
        s=(h*f).exp();w=(h*g).exp()
        f1=s+1/s;f2=w+1/w
        t1=(s-1/s)/f1;t2=(w-1/w)/f2
        return (f1/f2).ln(),h*f*g*(t1+t2)/y,f*t1-g*t2
    for _ in range(4):
        p0,y0,h0=dd(1);p1,y1,h1=dd(r);p2,y2,h2=dd(t)
        j,k,l,m=y1-y0,h1-h0,y2-y0,h2-h0
        v=r.ln()-p1+p0;u=t.ln()-p2+p0;det=j*m-k*l
        y+=(v*m-u*k)/det;h+=(u*j-v*l)/det
    i=int(y*Y);j=int(h*H)
    l=i-1;u=i+2
    v=Fraction(2*i+1,2*Y)
    f=v.limit_denominator(N)
    x0,y0=f.numerator,f.denominator
    if f<v:
        t0=(-pow(x0,-1,y0))%y0
        t0+=(N-t0)//y0*y0
        aa=(x0,y0,(1+x0*t0)//y0,t0)
    else:
        t0=pow(x0,-1,y0)
        t0+=(N-t0)//y0*y0
        aa=((x0*t0-1)//y0,t0,x0,y0)
    ans=(a,b,c,d,l,u,j,*aa)
    check(ans)
    return ans
def main():
    assert 2*Q<factorial(64)
    cand=list(candidates());print('Projective pairs',len(cand),flush=True)
    if '--generate' in sys.argv:
        rows=[]
        for a,b,c,d,_ in cand:
            try:rows.append(propose(a,b,c,d))
            except Exception:
                print('Failure at',a,b,c,d,'after',len(rows));raise
        cert.write_text(''.join('\t'.join(map(str,row))+'\n'for row in rows),encoding='ascii',newline='\n')
    lines=cert.read_text(encoding='ascii').splitlines()
    assert len(lines)==len(cand)
    for i,t in zip(cand,lines):
        row=tuple(map(int,t.split()))
        assert row[:4]==i[:4]
        check(row)
    print('All integer interval and Farey checks passed. Rational denominator bound',N)
if __name__=='__main__':main()
