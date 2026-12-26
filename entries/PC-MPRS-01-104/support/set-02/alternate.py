"""Independent enumeration and direct Taylor/Fraction certificate replay.
No dependence on the witness-construction routines. Python standard library.
"""
from math import gcd,factorial
from fractions import Fraction as Rat
from pathlib import Path
if not __debug__:raise RuntimeError('Do not use -O.')
S=10**65
Q=2**33
def ordered():
    out=set();seen=0
    for d in range(1,64,2):
        if (d+4)*(25*d)**3>256*82**3:break
        for c in range(d+4,1024*d,4):
            if c*(25*d)**3>256*82**3:break
            if gcd(c,d)>1:continue
            a=5
            while a**16*d**9*25**12<=4**16*82**12*c**9:
                for b in range(a-4,0,-4):
                    if b*b*c<=a*a*d:break
                    if gcd(a,b)>1:continue
                    seen+=1
                    R=Rat(a,b);T=Rat(c,d)
                    if c**4*(25*d)**3>4**4*(82*c)**3:continue
                    k1=max(a,(R*(T-1)/(T*(R-1))).numerator)
                    k2=max((T/R).numerator,((T-1)/(R-1)).numerator)
                    if k1**8 > 4**8*Rat(82,25)**6*(T*R)**3:continue
                    if k2**8 > 4**8*Rat(82,25)**6*(T*T/R)**3:continue
                    out.add((a,b,c,d))
                a+=2
    print('Alternate enumeration before last inequalities',seen,'survivors',len(out))
    return out
def encl(t):
    assert 0<t<=16
    a,b=t.numerator**2,t.denominator**2
    lo=hi=S
    for i in range(200,1,-2):
        q=b*i*(i-1)
        lo=S+lo*a//q
        hi=S+(hi*a+q-1)//q
    return lo,hi+1
def checkside(odds,T,expected):
    rows=[]
    for z in odds:
        p=z/(1+z)
        rows.append((*encl(T*p),*encl(T*(1-p))))
    for i in (0,1):
        a,b,c,d=rows[i];u,v,w,t=rows[i+1]
        r=odds[i+1]/odds[i]
        if expected[i]>0:assert u*c*r.denominator>b*t*r.numerator
        else:assert v*d*r.denominator<a*w*r.numerator
def main():
    assert 2*16**202*S<factorial(202)
    pending=ordered();count=0
    for ln in Path(__file__).with_name('brackets.tsv').read_text('ascii').splitlines():
        a,b,c,d,l,u,h,*_=map(int,ln.split())
        pending.remove((a,b,c,d))
        r=Rat(a,b);t=Rat(c,d);T=Rat(h,10**44)
        x,y=Rat(l,10**29),Rat(u,10**29)
        assert 0<x<y and x*x*r*t>1 and y*y*r<1
        checkside([x,r*x,t*x],T,(-1,1))
        checkside([y,r*y,t*y],T,(1,-1))
        z=(x+y)/2
        assert abs(z-z.limit_denominator(Q))>=(y-x)/2
        count+=1
    assert not pending and count==1064
    print('Direct Taylor degree 200, denominator-limited approximation:',count,'verified')
if __name__=='__main__':main()
