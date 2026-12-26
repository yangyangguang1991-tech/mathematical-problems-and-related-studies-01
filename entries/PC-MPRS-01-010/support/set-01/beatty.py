"""Integer interval certificate for exp(EulerGamma) and OEIS A093609/A093610.
The derivation of the Euler--Maclaurin enclosure is in Section 4 of the article.
"""
from fractions import Fraction as F
from hashlib import sha256
import json

def up(n,d):
    assert d>0
    return -((-n)//d)

def tangent(m):
    # P_0(X)=X, P_{r+1}=(1+X^2)P'_r. P_r(tan z)=d^r/dz^r tan z.
    p=[0,1]
    for r in range(1,2*m):
        d=[i*p[i] for i in range(1,len(p))]
        p=[u+v for u,v in zip(d+[0,0],[0,0]+d)]
        if r%2:
            yield p[0]

def enclose(n=20000,m=520,N=1450,places=2100,guard=20):
    S=10**(places+guard)
    # Scale all real endpoints by S. Do not round to nearest.
    lo=sum(S//j for j in range(1,n+1))-up(S,2*n)
    hi=sum(up(S,j) for j in range(1,n+1))-S//(2*n)
    for j,t in enumerate(tangent(m),1):
        q=4**j
        v=q*(q-1)*n**(2*j)
        u=(-1)**(j-1)*t*S
        lo+=u//v
        hi+=up(u,v)
    assert j==m
    rad=up(abs(u),v)
    lo-=rad
    hi+=rad
    assert 0<lo<=hi<11*S
    # Bound exp(gamma + log n) by positive Taylor terms.
    ll=hh=ol=oh=S
    for i in range(1,N+1):
        ll=ll*lo//(S*i)
        hh=up(hh*hi,S*i)
        ol+=ll
        oh+=hh
    # First omitted term / (1-hi/(S*(N+2))).
    oh+=up(hh*hi*(N+2),(N+1)*(S*(N+2)-hi))
    low=ol//(n*10**guard)
    high=up(oh,n*10**guard)
    assert high==low+1
    assert low//10**(places-45)==1781072417990197985236504103107179549169645214
    return low,high,10**places

def fence(lo,hi):
    # Adjacent fractions a/b, c/d enclosing [lo, hi] with mediant in (lo, hi).
    assert 0<lo<hi<1
    u,v=lo.numerator,lo.denominator
    w,z=hi.numerator,hi.denominator
    a,b,c,d=0,1,1,1
    stages=0
    while True:
        if (a+c)*v<=(b+d)*u:
            j=(b*u-a*v)//(c*v-d*u)
            assert j>=1
            a+=j*c
            b+=j*d
        elif (a+c)*z>=(b+d)*w:
            j=(c*z-d*w)//(b*w-a*z)
            assert j>=1
            c+=j*a
            d+=j*b
        else:
            break
        stages+=1
    assert b*c-a*d==1
    assert F(a,b)<=lo<F(a+c,b+d)<hi<=F(c,d)
    return dict(left=[a,b],right=[c,d],first_possible_denominator=b+d,
                guaranteed_through=b+d-2,steps=stages)

def run():
    assert list(tangent(6))==[1,2,16,272,7936,353792]
    l,h,D=enclose()
    cert=fence(F(D,D+h),F(D,D+l))
    assert cert['guaranteed_through']>=10**1000
    slopes=[(F(D+l,D),F(D+h,D),61),(F(D+h,h),F(D+l,l),69)]
    digests=[]
    for lower,upper,length in slopes:
        seq=[]
        for j in range(1,length+1):
            m=(j*lower)//1
            assert m==(j*upper)//1
            seq.append(m)
        digests.append(dict(count=len(seq),last=seq[-1],a7=seq[6],
                            csv_sha256=sha256(','.join(map(str,seq)).encode('ascii')).hexdigest()))
    p,q=F(D,h),F(D,l)
    convergents=[]
    a,b,c,d=0,1,1,0
    for i in range(7):
        k=p//1
        assert k==q//1
        a,b,c,d=c,d,a+k*c,b+k*d
        convergents.append([c,d])
        p,q=1/(q-k),1/(p-k)
    assert convergents[1:]==[[1,1],[1,2],[4,7],[5,9],[9,16],[32,57]]
    return dict(e_gamma_decimal_places=2100,e_gamma_scaled_strict_lower=l,
                e_gamma_scaled_strict_upper=h,reciprocal_convergents=convergents,
                alpha_farey=cert,oeis_terms=digests)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print(json.dumps(run(),indent=2))
