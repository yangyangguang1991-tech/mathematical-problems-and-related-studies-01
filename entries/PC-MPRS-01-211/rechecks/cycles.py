"""Independent checks of the first two moments in PC-MPRS-01-211."""
from fractions import Fraction
from math import exp, log, sqrt


def coefficients(size, one):
    # Differentiate the logarithm of P before recovering P.
    ell = [0*one]*(size+1)
    for j in range(1,size+1):
        v = one
        for k in range(j,size+1,j):
            ell[k] += v
            v /= -j
    p = [one]
    f = [one]
    for n in range(1,size+1):
        p.append(sum(ell[j]*p[n-j] for j in range(1,n+1))/n)
        f.append(sum(j*p[j]*f[n-j] for j in range(1,n+1))/n)
    d = [sum(p[j]*f[n-j] for j in range(1,n+1)) for n in range(size+1)]
    dd = [sum(p[j]*d[n-j] for j in range(1,n+1)) for n in range(size+1)]
    return p,f,d,dd


def check_exact(N=36):
    p,f,d,dd = coefficients(N,Fraction(1))
    # Direct product for components, followed by the unmarked
    # exponential series separated into powers indexed by K.
    q = [Fraction(1)]+[Fraction(0)]*N
    for j in range(1,N+1):
        for n in range(N,j-1,-1):
            q[n] += q[n-j]/j
    assert p == q
    layer = [Fraction(1)]+[Fraction(0)]*N
    for k in range(N+1):
        for n,t in enumerate(layer):
            f[n] -= t
            d[n] -= k*t
            dd[n] -= k*(k-1)*t
        layer = [sum((q[j]*layer[n-j] for j in range(1,n+1)),Fraction(0))/(k+1)
                 for n in range(N+1)]
    assert not any(f+d+dd)
    print("Exact coefficient, first and second factorial moment checks through",N)


def sample():
    _,f,d,dd = coefficients(1600,1.0)
    C = exp(-0.5772156649015329)
    D = C*(0.5-log(2))-1
    print("Numerical residuals, rounded. Columns give n, log coefficient, mean, variance.")
    for n in [100,400,1600]:
        mean = d[n]/f[n]
        variance = dd[n]/f[n]+mean-mean**2
        main = D-log(2*sqrt(3.141592653589793))+(0.25-C/2)*log(C)
        main += (C/2-0.75)*log(n)+2*sqrt(C*n)
        m = sqrt(C*n)+C/2*log(n)+D+0.25-C/2*(log(C)+1)
        v = 0.5*sqrt(C*n)+C/2*log(n)+D-C/2*(log(C)+2)
        print(n, *(format(x,'.5f') for x in (log(f[n])-main,mean-m,variance-v)))


if __name__ == '__main__':
    check_exact()
    sample()
