"""Compare two rigorous enclosures of the sharp absolute constant exp(gamma)."""
from euler import enclose, tangent, up


def bounds():
    r,m,prec,s,N=18,1800,36200,192,210
    n=1<<r
    S=1<<prec
    # One lower rounding per harmonic summand, 1/(2n) exact.
    lo=sum(S//i for i in range(1,n+1))-(S>>(r+1))
    hi=lo+n
    for j,t in enumerate(tangent(m),1):
        # B_{2j}/(2j n^{2j}) = (-1)^{j-1} T_j/[2^{2(r+1)j}(2^{2j}-1)]
        u=t if j%2 else -t
        v=(1<<(2*j))-1
        shift=prec-2*(r+1)*j
        term=((u<<shift) if shift>=0 else (u>>(-shift)))//v
        lo+=term
        hi+=term+1
    rad=abs(term)+1
    lo-=rad
    hi+=rad
    assert 0<lo<hi<14*S
    # Scale argument by 2^-s. Sum N terms after the constant. Tail ratio < 1/2.
    ll=hh=ol=oh=S
    for i in range(1,N+1):
        ll=(ll*lo>>(prec+s))//i
        hh=up(hh*hi,(S<<s)*i)
        ol+=ll
        oh+=hh
    oh+=2*up(hh*hi,(S<<s)*(N+1))
    for _ in range(s):
        ol=(ol*ol)>>prec
        oh=(oh*oh+S-1)>>prec
    return ol,oh,S<<r

def compare():
    # The two algorithms use different n, truncation lengths and rounding grids.
    a, b, d = enclose()
    low, high, step = bounds()
    assert a*step < low*d < high*d < b*step
    # The binary enclosure fixes the first 10,700 decimal places.
    scaled = low * 10**10700 // step
    assert scaled == high * 10**10700 // step
    assert scaled // 10**8600 == a
    print("Common decimal places", 2100)
    print("Decimal places from the binary enclosure", 10700)
    print("Lower decimal endpoint", str(a)[0] + "." + str(a)[1:])
    print("Upper decimal endpoint", str(b)[0] + "." + str(b)[1:])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    compare()
