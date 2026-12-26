"""Finite proof for the strict decrease of q_n for n >= 30.
Standard library, integer inequalities only. No external tables needed.
"""
import json
from math import factorial
from fractions import Fraction as F
from hashlib import sha256

def digest(a):
    return sha256(','.join(map(str,a)).encode('ascii')).hexdigest()

def major():
    # Upward bounds for k*|D_k| and [z^n] exp(sum |D_k| z^k)
    N=511
    t=10**24
    u=[0]*(N+1)
    u[1]=t
    for j in range(2,N//2+1):
        power=1
        for r in range(2,N//j+1):
            power*=j
            u[j*r]+=(t+power-1)//power  # j*r/(r*j^r)
    v=[t]
    for n in range(1,N+1):
        z=sum(u[k]*v[n-k] for k in range(1,n+1))
        v.append((z+n*t-1)//(n*t))
    peak,i=max((n*n*v[n],n) for n in range(256,N+1))
    assert peak<14*t
    # e^(3/2)<5 by a geometric upper bound
    for a,b in [(F(3,2),5)]:
        assert sum(a**i/factorial(i) for i in range(9))+2*a**9/factorial(9)<b
    # For c=2R(1), use the partial product and its omitted log-tail.
    m=1024
    h=sum(F(1,j) for j in range(1,m+1))
    assert h<8
    y=sum(h**i/factorial(i) for i in range(41))
    assert F(m+1,1)/y<F(562,1000)
    assert (1-F(1,2*m))*(m+1)/(y+2*h**41/factorial(41))>F(56,100)
    assert sum(F(1,factorial(i)) for i in range(6))**9>5000
    assert sum(F(1,factorial(i)) for i in range(6))**7>512
    assert 128+96+72+26==322 and 9+F(322,256)<11
    assert 10+F(76*9+220,512)<14
    assert F(5000,4999)**3<F(101,100)
    assert 5000*(F(5000,4999)**2-1)<3
    assert F(201,100)*(76*11+276)+30<2500
    assert sum(F(1,factorial(i)) for i in range(6))**10>15000
    assert F(201,100)*(76*12+276)+30<2475
    return dict(scale=t,max_scaled=peak,index=i,sha256=digest(v))

def signs(N=15000):
    # In each update round down. The final absolute error is <= N*(N+1) units.
    T=10**34
    a=[T]+[0]*N
    for j in range(1,N+1):
        for i in range(N,j-1,-1):
            a[i]+=a[i-j]//j
    gap,index=min((a[i-1]-a[i],i) for i in range(31,N+1))
    assert gap>N*(N+1)
    assert a[30]-a[29]>N*(N+1)
    # Exact small values using the LCM-free common denominator 36!
    d=factorial(36)
    b=[d]+[0]*36
    for j in range(1,37):
        for i in range(36,j-1,-1):
            x,r=divmod(b[i-j],j)
            assert r==0
            b[i]+=x
    assert all(0<=b[i]*T-a[i]*d<=N*(N+1)*d for i in range(37))
    extremes={}
    for s in [0,1]:
        def exact(k):return (k-s)**2*F(b[k-1]-b[k],d)
        low,high=exact(36),exact(31)
        assert 0<low<F(4,100) and high>F(78 if s==0 else 73,100)
        assert F(39,100)*F(14999,15000)**2>F(4,100)
        for k in range(31,N+1):
            e=(k-s)**2
            num=e*(a[k-1]-a[k])
            err=e*N*(N+1)
            if k!=36:assert (num-err)*low.denominator>T*low.numerator
            if k not in (31,35):assert (num+err)*high.denominator<T*high.numerator
        assert (high>exact(35)) if s==0 else (high<exact(35))
        extremes[str(s)]=dict(minimum=str(low),at31=str(high),at35=str(exact(35)))
    def test(s):
        return (31-s)**2*F(b[30]-b[31],d)-(35-s)**2*F(b[34]-b[35],d)
    i,j=F(0),F(1)
    for _ in range(80):
        z=(i+j)/2
        if test(z)>0:i=z
        else:j=z
    assert test(i)>0>test(j)
    v=i*10**18//1
    assert j*10**18//1==v
    extremes['switch_floor_18_digits']=v
    assert F(562,1000)+F(165,1000)<F(73,100)
    return dict(extremes=extremes,cutoff=N,scale=T,min_drop_units=gap,min_drop_target=index,
                max_error_units=N*(N+1),sha256=digest(a),
                increase_at_30=str(F(b[30]-b[29],d)),
                nondecreases_target=[i for i in range(1,31) if b[i]>=b[i-1]],
                ties_target=[i for i in range(1,31) if b[i]==b[i-1]])
def run():
    return dict(majorant=major(),coefficients=signs())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('No -O')
    print(json.dumps(run(),indent=2))
