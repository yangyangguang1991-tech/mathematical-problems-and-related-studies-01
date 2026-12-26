"""A directed binary fixed-point certificate for 10000 partial quotients of exp(gamma).
Exact integers. Converts only small integers to decimal. The table digest is checked separately.
"""
import json
from hashlib import sha256
from beatty import tangent,up

def hexdigest(k):
    return sha256(format(k,'x').encode('ascii')).hexdigest()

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

def cf_common(lo,hi,d):
    # Rational endpoints lo/d and hi/d. A reciprocal reverses endpoints.
    a,b,c,e=lo,d,hi,d
    while b and e:
        u,j=divmod(a,b)
        v,k=divmod(c,e)
        if u!=v:break
        yield u
        a,b,c,e=e,k,b,j

def run():
    lo,hi,D=bounds()
    floor10=lo*10**10700//D
    assert floor10==hi*10**10700//D
    digits=list(cf_common(lo,hi,D))
    assert len(digits)>=10000
    def digest(seq):
        return sha256(','.join(str(t) for t in seq).encode('ascii')).hexdigest()
    preset=digits[:10000]
    assert preset[-1]==75
    # The convergents at 9998 and 9999 bracket k strictly.
    a,b,c,d=0,1,1,0
    for t in preset:
        a,b,c,d=c,d,a+t*c,b+t*d
    assert b*c-a*d==1
    assert a*D < b*lo and d*hi < c*D
    assert (b+d).bit_length()>=17000
    assert a+b+c+d-2>=10**5173
    # The two rational endpoints of the entire CF cylinder give an even larger bound.
    assert (a+c)*D < (b+d)*lo
    T=a+b+2*(c+d)
    assert T-2>=10**5173
    # Test the exact integer X=10^5173 as well as the uniform range.
    X=10**5173
    offsets=[]
    for A,B,C,F in [(D+lo,D,D+hi,D),(D+hi,hi,D+lo,lo)]:
        k=(X+1)*F//C
        assert k==(X+1)*B//A
        z=[i*A//B for i in (k,k+1)]
        assert z==[i*C//F for i in (k,k+1)]
        assert z[0]<=X<z[1]
        offsets.append([j-X for j in z])
    power=0
    q=T-2
    while q>=10:
        q//=10
        power+=1
    return dict(scaled_exponent=10700,floor_hex_sha256=hexdigest(floor10),
                cf_certified_prefix=len(digits),A094644=dict(start=0,count=len(preset),
                last=preset[-1],csv_sha256=digest(preset)),q9999_bits=d.bit_length(),
                cf_cylinder_T_hex=hex(T),T_minus_2_decimal_exponent=power,
                offsets_at_ten_to_5173=offsets)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    print(json.dumps(run(),indent=2))
