"""Sharpened absolute estimates and ranks 41,42. All code uses rational bounds."""
import json
from fractions import Fraction as F
from math import factorial
from distinct import major
def run():
    # Evaluate the sharpened rational bounds for ranks 41 and 42.
    a=F(3,2)
    assert sum(a**i/factorial(i) for i in range(9))+2*a**9/factorial(9)<F(9,2)
    b=major()
    assert b['max_scaled']<5*b['scale']
    assert 9+F(62*9+198,512)<11
    assert (F(201,100)*(62*12+242)+27)/15000<F(134,1000)
    assert (F(56,100)-F(134,1000))*F(14999,15000)**2>F(42,100)
    assert F(562,1000)+F(134,1000)<=F(696,1000)
    # Round up. Since the product has nonnegative coefficients,
    # the propagated error after j steps is <= j*(j+1) units.
    N=15000
    T=10**26
    u=[T]+[0]*N
    for j in range(1,N+1):
        for k in range(N,j-1,-1):
            u[k]+=(u[k-j]+j-1)//j
    # Independent exact coefficients through 42 via the logarithmic derivative
    logd=[F(0)]*43
    for j in range(1,43):
        for k in range(1,42//j+1):
            logd[j*k]+=F((-1)**(k+1),j**(k-1))
    c=[F(1)]
    for n in range(1,43):
        c.append(sum(logd[j]*c[n-j] for j in range(1,n+1))/n)
        assert 0<=u[n]-c[n]*T<=N*(N+1)
    ans={}
    for s in (0,1):
        def f(n):return (n-s)**2*(c[n-1]-c[n])
        assert 0<f(36)<f(42)<F(42,100)<F(696,1000)<f(41)<min(f(31),f(35))
        for n in range(31,N+1):
            if n in [31,35,36,41,42]:continue
            v=(n-s)**2*(u[n-1]-u[n])
            e=(n-s)**2*N*(N+1)
            assert (v-e)*f(42).denominator>f(42).numerator*T
            assert (v+e)*f(41).denominator<f(41).numerator*T
        ans[str(s)]={str(k):str(f(k)) for k in (36,42,41,31,35)}
    return ans
if __name__=='__main__':
    if not __debug__:raise RuntimeError('No -O')
    print(json.dumps(run(),indent=2))
