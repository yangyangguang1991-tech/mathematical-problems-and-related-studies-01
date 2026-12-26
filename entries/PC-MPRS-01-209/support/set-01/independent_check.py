"""Exact coefficients, brute valley counts and separate rational bounds.

All needed input is here. Does not import the interval certificate.
"""
import json
from fractions import Fraction as F
from itertools import groupby

N = 570


def extend(parts, step):
    out = parts.copy()
    for n in range(step, len(out)):
        out[n] += out[n-step]
    return out


def shifted_functions(nmax):
    u = [0]*(nmax+1)
    g = u.copy()
    for j in reversed(range(nmax)):
        d = j+1
        e = [0]*(nmax+1)
        for n in range(d, nmax+1):
            e[n] = u[n-d] + e[n-d]
        base = extend(extend(g,d),d)
        # Quotient of base by 1-e. Only nonzero product terms matter.
        for n in range(3*j+5, nmax+1):
            base[n] += sum(e[k]*base[n-k] for k in range(2*j+3,n-j-1))
        g = base
        u = extend(extend(u,d),d)
        for n in range(d, nmax+1,d):
            g[n] += 1
            u[n] += 1
        if j == 1:
            g1, u1 = g.copy(), u.copy()
        if j == 0:
            e0 = e
    return g, u, g1, u1, e0


def peak_product(nmax, shift):
    """Independent U_j from highest part, with unmarked plateau."""
    product = [1]+[0]*nmax
    coeff = [0]*(nmax+1)
    for d in range(shift+1,nmax+1):
        once = extend(product,d)
        for n in range(d,nmax+1):
            coeff[n] += once[n-d]
        product = extend(once,d)
    return coeff


def strand_series(nmax):
    """Two partitions with lengths equal or differing by one."""
    out = [1]+[0]*nmax
    square = [1]+[0]*nmax
    for r in range(1, (nmax+1)//2+1):
        odd = extend(square,r)
        square = extend(odd,r)
        for n in range(2*r-1,nmax+1):
            out[n] += odd[n-(2*r-1)]
        for n in range(2*r,nmax+1):
            out[n] += square[n-2*r]
    return out


def all_compositions(n):
    if not n:
        yield ()
        return
    for cut in range(1,n+1):
        for rest in all_compositions(n-cut):
            yield (cut,)+rest


def brute(n):
    bars = stacks = strands = 0
    for c in all_compositions(n):
        heights = [k for k, _ in groupby(c)]
        valleys = [b for a,b,d in zip(heights,heights[1:],heights[2:])
                   if a>b<d]
        bars += all(a<=b for a,b in zip(valleys,valleys[1:]))
        stacks += not valleys
        strands += all(a>=b for a,b in zip(c,c[2:]))
    return bars,stacks,strands


def exact_polynomial(coeff,x):
    """Evaluate a polynomial over the rationals without rounding."""
    numerator, denominator = 0,1
    for a in reversed(coeff):
        denominator *= x.denominator
        numerator = numerator*x.numerator+a*denominator
    return F(numerator,denominator)


def decimal(x,digits,upper=False):
    y = x*10**digits
    k = -(-y.numerator//y.denominator) if upper else y.numerator//y.denominator
    a,b=divmod(k,10**digits)
    return str(a)+"."+str(b).zfill(digits)


def box(lo,hi,digits=27):
    return [decimal(lo,digits),decimal(hi,digits,True)]


def run():
    d, u, g1, u1, e = shifted_functions(N)
    assert u1==peak_product(N,1) and u==peak_product(N,0)
    a = strand_series(N)
    for i in range(1,N+1):
        assert u[i]-u[i-1]==a[i-1]
    assert e[:3]==[0,0,0] and all(e[k]==a[k-2] for k in range(3,N+1))
    # Compare the crank/partial-theta proof directly in Z[[q]].
    weighted = a.copy()
    for k in range(1,N+1):
        for _ in range(2):
            for n in range(N,k-1,-1):
                weighted[n] -= weighted[n-k]
    target = [0]*(N+1)
    r = 1
    while r*(r+1)//2 <= N+1:
        t = r*(r+1)//2
        sign = 1 if r%2 else -1
        target[t-1] += sign
        if t <= N:
            target[t] -= sign
        r += 1
    assert weighted == target
    for i in range(1,18):
        assert brute(i)==(d[i],u[i],a[i])
    lo=F("0.50596515770080666537292224451833313")
    hi=F("0.50596515770080666537292224451833315")
    tail=F(17,20)**(N+1)
    assert exact_polynomial(e,lo)+14*tail<1<exact_polynomial(e,hi)
    dg=[k*e[k] for k in range(1,N+1)]
    s0,s1=exact_polynomial(dg,lo),exact_polynomial(dg,hi)+28*(N+1)*tail
    # Independent of backward real recursion: apply the positive G_1 series.
    g0,g2=exact_polynomial(g1,lo),exact_polynomial(g1,hi)+9*tail
    c0,c1=g0/(hi*(1-lo)**2*s1),g2/(lo*(1-hi)**2*s0)
    assert decimal(c0,29)==decimal(c1,29)=="0.60390151906189910496030721536"
    pub=F("1.9764206780767492582")
    assert F(1,lo)<pub and F("0.6039015148966519")<c0
    ratio=F(d[100],d[99])
    return {"maximum_area_for_exact_coefficients":N,"brute_all_compositions_through":17,
            "nonempty_compositions_enumerated":2**17-1,
            "d_99":str(d[99]),"d_100":str(d[100]),
            "finite_ratio_100":box(ratio,ratio,25),"rho":box(lo,hi),
            "growth":box(1/hi,1/lo),"amplitude":box(c0,c1),
            "verified_stack_differences_through":N,
            "independent_stack_product_and_shifted_counts":True,
            "crank_partial_theta_and_E0_cross_checks":True}


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
