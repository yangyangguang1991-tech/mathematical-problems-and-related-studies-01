"""All finite proof obligations. Python 3.10+ standard library. No floats or network."""
from fractions import Fraction as F
from math import comb, factorial, isqrt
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

def tables():
    # Multiplication by z^n+(n-1) adds the new permutation element.
    p=[1]
    diag=[1]
    flat=[]
    for n in range(1,452):
        tmp=[0]*(min(1275 if n<=50 else 451,len(p)-1+n)+1)
        for k,v in enumerate(p[:len(tmp)]):
            tmp[k]+=(n-1)*v
            if k+n<len(tmp):tmp[k+n]+=v
        p=tmp
        diag.append(p[n])
        if n<=50:
            assert len(p)==1+n*(n+1)//2 and sum(p)==factorial(n)
            flat+=p[1:]
    assert len(flat)==22100
    def summarize(seq):
        return dict(count=len(seq),sha256=sha256(','.join(map(str,seq)).encode()).hexdigest())
    return diag,dict(A368246=summarize(diag),A143946=summarize(flat))

def log1p(t):
    assert 0<=t<=F(1,2)
    x=t/(2+t)
    # Shift to atanh series, x <= 1/5. Work with rational fixed-point enclosures.
    U=10**55
    v=x.numerator*U//x.denominator
    w=v+1
    p=v;q=w;lo=hi=0
    for j in range(37):
        lo+=2*p//(2*j+1)
        hi+=(2*q+2*j)//(2*j+1)
        p=p*v*v//(U*U)
        q=(q*w*w+U*U-1)//(U*U)
    return F(lo,U),F(hi+3*q,U)

def main_constants(diag,h,g,c,f):
    # Select t=r-2 by bisection, f0=ell+(t/2−1−ell)log(1+t).
    beta=F(h,f);e=beta-F(1,2)
    a,b=F(0),F(1,2)
    for j in range(96):
        t=(a+b)/2
        l,r=log1p(t)
        if e+(t/2-1-e)*r>0:a=t
        elif e+F(1,f)+(t/2-1-e-F(1,f))*l<0:b=t
        else:raise ArithmeticError(j)
    assert a>F(19,100) and b<F(20,100)
    t=a
    l,lu=log1p(t)
    l2,l2u=log1p(t/2)
    # Integral of log(1+s)/(2+s). Coefficients alternate with magnitudes <=1.
    coef=F(0);jt=F(0)
    for k in range(1,56):
        coef=coef/2+F(1,2*k)
        jt+=(-1)**(k-1)*coef*t**(k+1)/(k+1)
    # Error <= 2*t**57 < 10^-38. Avoid high powers of arbitrary input in output.
    assert 2*t**57<F(1,10**38)
    assert lu-l<F(1,10**48) and l2u-l2<F(1,10**48)
    P=(beta+F(1,2))*beta-F(1,2)+e*l2+((1+t)*l-t)/2-(2+e)*jt
    integral=2*P-e
    E=[0,1,2,3,4,14,20,21]
    r0=-1-2*sum((-1)**i*F(diag[i],factorial(i-1)) for i in E if i)
    r1=-F(1,2)+2*sum((-1)**i for i in E)
    C=F(c,f)
    S=r0+r1*C
    A=S+C*integral
    B=S+C*(1+2*beta**2-beta)
    # Error in every displayed central value is <10^-26. Verify rounding with padding.
    def fmt(x):
        scale=10**22
        pad=F(1,10**26)
        j=(x-pad)*scale//1
        assert (x+pad)*scale//1==j
        return str(j//scale)+'.'+str(j%scale).zfill(22)
    sr=F(isqrt(2*c*f),f)
    return dict(S_rational=str(r0),S_c_multiplier=str(r1),S=fmt(S),root=fmt(2+t),
                integral_abs=fmt(integral),sample_constant=fmt(A),poisson_constant=fmt(B),
                next_magnitude=fmt(sr))
def run():
    h,g,c,f=constants()
    diag,T=tables()
    return dict(scale=f,log2_floor=h,gamma_floor=g,c_floor=c,
                D_J_ceiling_units_1e_minus_6=bounds_DJ(),signs=small_signs(8194,c,f),
                tables=T,estimates_truncated_22_places=main_constants(diag,h,g,c,f))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    print(json.dumps(run(),indent=2))
