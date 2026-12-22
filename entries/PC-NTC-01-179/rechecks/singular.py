"""Independent coefficients for both diagonal modular polynomials and the CM bounds."""
from math import gcd,comb
from fractions import Fraction as F


def mul(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            c[i+j]=c.get(i+j,0)+x*y
    return {k:v for k,v in c.items() if v}


def add(a,b,f=1):
    c=dict(a)
    for i,x in b.items():
        c[i]=c.get(i,0)+f*x
    return {k:v for k,v in c.items() if v}


def coefficients(n=22):
    # Delta/Q via the binomial expansion, then solve by division.
    e={0:1}
    d={0:1}
    for i in range(1,n+2):
        e[i]=240*sum(j**3 for j in range(1,i+1) if i%j==0)
        w={i*k:(-1)**k*comb(24,k) for k in range(1+min(24,(n+1)//i))}
        d={k:v for k,v in mul(d,w).items() if k<=n+1}
    a=mul(e,mul(e,e))
    j={}
    for i in range(n+2):
        j[i-1]=a.get(i,0)-sum(d.get(k,0)*j[i-k-1] for k in range(1,i+1))
    return j


def check(j,p,roots):
    # Work in t=Q^(1/p). The conjugate products are computed via
    # f(t) f(-t) or the norm in the cubic-root cyclotomic field.
    g={p*k:v for k,v in j.items()}
    gp={p*p*k:v for k,v in j.items()}
    f=add(g,j,-1)
    if p==2:
        norm=mul(f,{k:(-v if k%2 else v) for k,v in f.items()})
    else:
        real={k:v if k%3==0 else -v for k,v in f.items() if k%3!=1}
        imag={k:v if k%3==1 else -v for k,v in f.items() if k%3}
        norm=mul(f,add(add(mul(real,real),mul(imag,imag)),mul(real,imag),-1))
    assert all(k%p==0 for k in norm)
    lhs=mul(add(g,gp,-1),norm)
    rhs={0:-1}
    for root in roots:
        rhs=mul(rhs,add(g,{0:-root}))
    assert min(lhs)==min(rhs)==-2*p*p
    assert all(lhs.get(i,0)==rhs.get(i,0) for i in range(-2*p*p,1))
    print('level',p,'coefficients',[lhs.get(i,0) for i in range(-2*p*p,1,p)])


def forms(D):
    return [(a,b,(b*b+D)//(4*a)) for a in range(1,D+1) if 3*a*a<=D
            for b in range(-a+1,a+1) if (b*b+D)%(4*a)==0
            and (b*b+D>4*a*a or (b*b+D==4*a*a and b>=0))
            and gcd(a,b,(b*b+D)//(4*a))==1]


def lower_exp(t):
    a=s=F(1)
    for i in range(1,30):
        a*=t/i
        s+=a
    return s


def main():
    j=coefficients()
    check(j,2,[1728,8000,-3375,-3375])
    check(j,3,[0,54000,8000,8000,-32768,-32768])
    for D in [3,4,7,8,11,12]:
        assert len(forms(D))==1
        print('forms',D,forms(D))
    for i in range(-2,5):
        u=F(2)**i
        z=256*(1-u)**3/u**2
        assert z.denominator==1
        print('u',u,'j',z)
    assert lower_exp(F(314,100)*F(282,100)/2)>80
    assert lower_exp(F(314,100)*F(387,100)/2)>400
    assert F(282,100)**2<8 and F(387,100)**2<15
    assert 80**2-2079>3375 and 80**2-2079>80**2/2
    assert 2048*64 < 400**2-2079
    assert 256*F(9,8)**3 < 400*(1-F(2079,400**2))
    assert 12*(1-F(3871,400**2))>1+F(3871,400)
    assert 80**3 > 512 * 23
    assert lower_exp(F(314,100)*F(264,100))>1000
    print('Rational bounds checked')


if __name__=='__main__':
    main()
