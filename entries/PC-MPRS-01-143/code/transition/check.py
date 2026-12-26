"""Integer and rational checks for PC-MPRS-01-146 and PC-MPRS-01-143, Python 3.11+. No network."""
from fractions import Fraction as R
from collections import Counter
if not __debug__:
    raise SystemExit("Enable assertions.")

def log_bounds(x,n=14):
    assert x>=1
    z=(x-1)/(x+1)
    lo=2*sum(z**(2*k+1)/(2*k+1) for k in range(n))
    return lo,lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def cubic(b):
    return -1+18*b-9*b**2-54*b**3

def p(s):
    return 1/(R(1,3)-s)-1/(R(2,3)+s)

def exact():
    m=10**6
    L,H=R(57805,m),R(57806,m)
    for b in (L,H,R(1,15),R(1,16),R(1,17)):
        a=R(1,3)-b
        assert 2-81*a*a*(1-2*a)*(1-a)==3*b*cubic(b)
    assert cubic(L)<0<cubic(H) and L>R(1,18)
    print("Cubic signs at 57805 and 57806 millionths, scaled by 10^18:",cubic(L)*m**3,cubic(H)*m**3)
    m=10**16
    lo,hi=m//4,m//3
    def sign(a):
        return 81*a*a*(m-2*a)*(m-a)-2*m**4
    while hi-lo>1:
        mid=(lo+hi)//2
        if sign(mid)<0: lo=mid
        else: hi=mid
    assert sign(lo)<0<sign(hi)
    assert R(1,3)-H < R(lo,m) < R(hi,m) < R(1,3)-L
    print("Transition root:",lo,"/ 10^16 < alpha <",hi,"/ 10^16")
    assert p(H)<R(9,4) and R(2,5)<p(-2*H)<p(-2*L)<R(1,2)
    assert p(-L)<R(19,20) and 8*L>R(23,50) and 45*L/4>R(16,25)
    assert 348**2-4*489*69 == -13860
    assert R(5,4)**2-4*R(41,25)*R(1,4)<0 and R(19,30)<R(16,25)
    # Compare coefficients via evaluations at distinct arguments (degree <= 2).
    for h in [R(0),R(1,5),R(3,8),R(1)]:
        v=3*h-R(1,2)
        assert R(39,80)+2*v/5+23*v*v/100-9*h/4+3*h*h/8==(489*h*h-348*h+69)/200
        rhs=3*h+h*h/4
        def low(v):
            return 19*v/8-v*v/4
        def high(v):
            return low(v)-(v-R(1,2))/4
        assert rhs-high(3*h-1)==(4*h-3)*(5*h-6)/8
        assert rhs-high(h+R(1,2))==(4*h-3)*(h+3)/8
        assert rhs-low(h)==5*h/8+h*h/2
        assert rhs-low(4*h/3)==h*(25*h-6)/36
        assert rhs-high(5*h/3-R(1,6))==(68*h*h-49*h+17)/72
    assert 49**2-4*68*17 < 0
    low0,high0=log_bounds(R(4,3))
    assert R(17,20)<3*low0<3*high0<R(7,8)
    assert log_bounds(R(297,200))[1]<R(2,5)
    b=R(29,40)
    assert 12*(1-b)*(2*b-1)==R(297,200)
    assert -1/(1-b)+2/(2*b-1)==R(80,99)<R(17,20)
    r=R(2,3)
    assert R(2,5)+R(80,99)*(r-b)<R(17,20)*(r-R(1,4))
    print("Weight bounds, five polynomial comparisons, logarithms and tangent: passed.")

def model(n,first,k):
    if n%6==0 and 2*k==n:
        return [j for j in range(k) if 3*j>=n]
    if n%6==0 and k==n and 3*first>=n:
        return [j for j in range(n) if (3*j>=n and 2*j<n) or 3*j>=2*n]
    if n%12==0 and 4*first==n and k in (n//3,2*n//3,n):
        return [j for j in range(k) if any(i*n<=4*j and 3*j<i*n for i in (1,2,3))]
    if k==n and n%6==0 and 3*first<n:
        return [j for j in range(n) if first<=j<n//3 or n-2*first<=j<n//2
                or 2*first<=j<2*n//3 or n-first<=j]
    return []

def grid(n):
    """All feasible open unit-grid unions, grid endpoints omitted.
    The strongest tested lower cutoff is min(first/n, 1/3), t the last
    right endpoint. Powers compare the integrals without taking logs.
    """
    totals=Counter()
    for first in range((n+3)//4,n):
        a=min(R(first,n),R(1,3))
        alt=1/(18*a*a*(1-2*a)*(1-a))
        ec=max(R(9,4),alt)
        assert R(9,4)!=alt or a==R(1,3)
        rhs=[(ec.numerator**k,ec.denominator**k) for k in range(n+1)]
        def visit(chosen,pairs,num,den):
            k=chosen[-1]+1
            top,bot=rhs[k]
            left=num**n*bot
            right=den**n*top
            assert left<=right, (n,chosen)
            totals['sets']+=1
            if left==right:
                assert chosen==model(n,first,k), (n,chosen)
                totals['equal']+=1
                totals['t='+str(R(k,n))]+=1
            # A sum of r cells meets 1 iff their left indices sum to j<n<j+r.
            for j in range(k,n):
                if 2*j==n-1 or n-1-j in chosen:
                    continue
                nxt=chosen+[j]
                new=pairs|{j+z for z in nxt}
                if n-1-j in new or n-2-j in new:
                    continue
                visit(nxt,new,num*(j+1),den*j)
        if 2*first!=n-1 and 3*first not in (n-1,n-2):
            visit([first],{2*first},first+1,first)
    return totals

if __name__=='__main__':
    exact()
    totals=Counter()
    for n in range(4,29):
        totals.update(grid(n))
    print("Open grids d = 4..28:",dict(sorted(totals.items())))
    print("Finite checks verify the listed comparisons and grid cases only.")
