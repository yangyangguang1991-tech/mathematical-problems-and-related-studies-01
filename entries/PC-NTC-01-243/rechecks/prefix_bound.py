"""Bounds used in the proof of the prefix estimate. Run with assertions enabled."""
if not __debug__: raise RuntimeError("Enable assertions")
from fractions import Fraction as F
from math import comb, factorial
from hashlib import sha256
import json

def ceil(q):
    return -((-q)//1)

def gamma_bounds(n=128,m=15):
    B=[F(1)]
    for k in range(1,2*m+1):
        B.append(-sum(comb(k+1,j)*B[j] for j in range(k))/(k+1))
    v=[B[j]/(j*n**j) for j in range(2,2*m+1,2)]
    s=sum(F(1,j) for j in range(1,n+1))-F(1,2*n)+sum(v)
    return s-abs(v[-1]),s+abs(v[-1])

def constants():
    # log 2, Euler gamma, exp(-gamma). Arguments are rational throughout.
    h=sum(F(2,3**(2*j+1)*(2*j+1)) for j in range(75))
    lo,hi=h,h+F(9,4*3**151)
    a,b=gamma_bounds()
    ga,gb=a-7*hi,b-7*lo
    assert F(577,1000)<ga<gb<F(578,1000)
    # Reciprocal via the positive exponential series with a geometric tail.
    x=sum(ga**j/factorial(j) for j in range(45))
    y=sum(gb**j/factorial(j) for j in range(45))+2*gb**45/factorial(45)
    assert gb<1
    f=10**36
    def enc(p,q):
        L=p*f//1
        assert L+1>=ceil(q*f)
        return L
    return enc(lo,hi),enc(ga,gb),enc(1/y,1/x),f

def bounds_DJ():
    # Exact log coefficients. J_j=(D_j-J_{j-1}) for j>0.
    h,g,c,f=constants()
    assert h+g>f and 2*(h+g+2)<3*f
    N=511
    D=[F(0)]+[F((-1)**(i+1),i) for i in range(1,N+1)]
    for j in range(2,N):
        for k in range(1,N//(j+1)+1):
            D[(j+1)*k]+=F((-1)**(1+j*k),k*j**k)
    s=F(h+g+1,f)
    J=[abs(s)+F(1,f)]
    for j in range(1,256):
        s=D[j]-s
        J.append(abs(s)+F(1,f))
    results={}
    for A,name in [(list(map(abs,D[:256])),'D'),(J,'J')]:
        sm=sum(A); mom=sum(i*t for i,t in enumerate(A))
        assert sm<F(217,100) and mom<9
        results[name]=[ceil(sm*10**6),ceil(mom*10**6)]
    # Majorant for 256..511, upper bounds in units 1/f.
    U=[ceil(abs(t)*j*f) for j,t in enumerate(D)]
    V=[f]
    for j in range(1,N+1):
        t=sum(U[k]*V[j-k] for k in range(1,j+1))
        V.append((t+j*f-1)//(j*f))
    maximum=max(j*j*V[j] for j in range(256,512))
    assert maximum<10*f
    # Infinite geometric sums used in the analytic tail bounds.
    x=F(1,7)
    s0=1/(1-x);s1=x/(1-x)**2;s2=x*(1+x)/(1-x)**3;s3=x*(1+4*x+x*x)/(1-x)**4
    v=16*s0+8*s1+s2
    w=64*s0+48*s1+12*s2+s3
    assert (F(8,7)**4)*w<150
    assert F(8,7)**3*(F(1,3)+F(1,7))*v<15
    assert 48*256**3<2**32
    n=256
    assert F(n,n-1)+2*n*(F(n,n-2)**2-1)+9*F(n,n-3)**3+F(151,n)<20
    assert F(n,n-1)+n*(F(n,n-1)**2-1)+F(2,3)*F(n,n-1)**3<4
    assert F(3,2)*n*(F(n,n-2)**2-1)+9*F(n,n-2)**3<16
    # L(512)<13; L(8192)<16. The error bounds decrease beyond the endpoints.
    assert 10+F(800+116*13,512)<24
    n,L=8192,16
    x0=F(40*(10*n+140*L),n*n)+F(30*L+24,n)
    x1=((848+116*L)*(F(11,5)+F(14*L,n))+6*L+2)/n
    assert x0<F(12,100) and x1<F(77,100) and x0+x1<1
    results.update(max_majorant_millionths=(10**6*maximum+f-1)//f)
    return results

def small_signs(N,c,f):
    # Lower rounding for G. Roundoff at most N*N units by the product bound.
    low=[f]+[0]*(N-1)
    for j in range(1,N-1):
        k=j+1
        for i in range(N-1,k-1,-1):
            low[i]+=low[i-k]//j
    slack=N*N
    a=[0]+low
    exc=[]
    sep=[]
    for m,v in enumerate(a):
        if v>c+1:
            sign=1; margin=v-c-1
        elif v+slack<c:
            sign=-1; margin=c-v-slack
        else:
            raise ArithmeticError(m)
        if sign!=(-1)**m:exc.append(m)
        sep.append((margin,m))
    assert exc==[0,1,2,3,4,14,20,21]
    minmargin,idx=min(sep)
    assert minmargin>f//10**8
    return dict(last=N,exceptions=exc,min_gap_floor_scaled=minmargin,index=idx,
                floor_array_sha256=sha256(','.join(map(str,a)).encode()).hexdigest())

if __name__ == "__main__":
    h, g, c, f = constants()
    assert c // (10**21) == 561459483566885
    print("scale", f, "c floor", c)
    print(json.dumps(bounds_DJ(), sort_keys=True))
    print(json.dumps(small_signs(8194, c, f), sort_keys=True))
    # Check the fixed-site correction as a linear expression in c.
    p = [F(1)] + [F(0)]*20
    for j in range(2, 21):
        for k in range(20, j-1, -1):
            p[k] += p[k-j]/(j-1)
    exc = (0, 1, 2, 3, 4, 14, 20, 21)
    assert -1-2*sum((-1)**m*p[m-1] for m in exc if m) == F(67832089, 76744800)
    assert -F(1, 2)+2*sum((-1)**m for m in exc) == F(7, 2)
    print("absolute deviation identity verified")
