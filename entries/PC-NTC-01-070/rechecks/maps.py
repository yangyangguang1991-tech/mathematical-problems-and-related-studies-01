"""Exact determinant identities for the six maps in the square-weight calculation."""
from fractions import Fraction
from math import gcd,lcm,isqrt
MAPS = [
    ((0, 10), (1,)),
    ((225,-600,-250,200,25), (-60,-8,20)),
    ((-1350,9900,-450,-6200,150,1100,50), (765,-102,-405,-4,51,10,5)),
    ((675,0,-350,0,75), (51,0,-22,0,3)),
    ((150,50), (11,5)),
    ((25,), (2,)),
]

def det(a):
    n=len(a)
    a=[row[:] for row in a]
    sign=1
    prev=1
    for i in range(n-1):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None:
            return 0
        if k!=i:
            a[i],a[k]=a[k],a[i]
            sign=-sign
        pivot=a[i][i]
        for k in range(i+1,n):
            for j in range(i+1,n):
                v=a[k][j]*pivot-a[i][j]*a[k][i]
                a[k][j],rem=divmod(v,prev)
                assert rem==0
        prev=pivot
    return sign*a[-1][-1] if n else 1

def evaluate(a,x):
    v=0
    for b in reversed(a):
        v=v*x+b
    return v

def multiply(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            r[i+j]+=x*y
    return r

def sub(a,b):
    t=[0]*max(len(a),len(b))
    for i,v in enumerate(a):
        t[i]+=v
    for i,v in enumerate(b):
        t[i]-=v
    while t and t[-1]==0:
        t.pop()
    assert t
    c=gcd(*t)
    return [v//c for v in t]

def interpolate(f,n):
    r=[Fraction(0)]*(n+1)
    basis=[Fraction(1)]
    for i in range(n+1):
        c=Fraction(f(i)-evaluate(r,i),evaluate(basis,i))
        for j,x in enumerate(basis):
            r[j]+=x*c
        basis=multiply(basis,[-i,1])
    k=lcm(*(x.denominator for x in r))
    return sub([int(x*k) for x in r],[])

def divisors(n):
    n=abs(n)
    assert 0<n<10**14
    return {v for i in range(1,isqrt(n)+1) if n%i==0 for v in [i,n//i]}

def roots(t):
    r=set()
    while t[0]==0:
        r.add(Fraction(0))
        t=t[1:]
    for p in divisors(t[0]):
        for q in divisors(t[-1]):
            if gcd(p,q)!=1:
                continue
            for a in [-p,p]:
                if not sum(x*a**j*q**(len(t)-1-j) for j,x in enumerate(t)):
                    r.add(Fraction(a,q))
    return r

def bordered(s,x,c):
    v=[0,-4,-1,4,1,0,1,4,-1,-4]
    upper=[[15*(i==j)+x*v[(i-j)%10] for j in range(10)]
           +[15*v[(i+j+1)%10] for j in range(s)] for i in range(10)]
    lower=[[-int(i==j) for j in range(10)]+[c]*s for i in range(s)]
    return det(upper+lower)

def resultant(f,g):
    a,b=len(f)-1,len(g)-1
    t=[[0]*i+f+[0]*(b-1-i) for i in range(b)]
    t+=[[0]*i+g+[0]*(a-1-i) for i in range(a)]
    return abs(det(t))

def constants():
    p=[25,-32,17,-12]
    q=[3,-2,8,-2,3]
    d=[1,0,1,0,1,0,1,0,1]
    w=[0,4,-3,-2,1,0,-1,2,3,-4]
    a=[0]*8
    for j in range(9,1,-1):
        a[j-2]=w[j]
        w[j-2]+=w[j]
    assert w[:2]==[0,0]
    assert resultant(a,d)==5**4*11**2
    assert resultant(p,q)==2**2*3**9
    print('Cubic resultants',resultant(a,d),resultant(p,q))
    for b in range(5,101,5):
        for y in (b**10,b**100):
            assert gcd(evaluate(p,y),evaluate(q,y))==1+(b%2)
            assert gcd(evaluate(a,y),evaluate(d,y))==1

def run():
    constants()
    bad=set()
    for x in range(11):
        assert bordered(0,x,0)==15**2*(225-45*x*x)**2*(225-125*x*x)**2
    for s,(p,q) in enumerate(MAPS):
        # Independent determinant representation of L and L+11^t.
        for x in range(19):
            h=bordered(s,x,0)
            u=bordered(s,x,1)
            assert (10*x*h+15*(u-h))*evaluate(q,x)==h*evaluate(p,x)
        a=roots(interpolate(lambda x:bordered(s,x,0),10-s))
        b=roots(q)
        c=set()
        if s:
            w,z=MAPS[s-1]
            c=roots(sub(multiply(p,z),multiply(q,w)))
        bad.update(a|b|c)
        print('s',s,'singular',*[str(v) for v in sorted(a)],'poles',*[str(v) for v in sorted(b)],
              'ties',*[str(v) for v in sorted(c)])
    assert bad=={Fraction(-11,5),-1,1}
    assert evaluate(MAPS[1][0],0)*4==-15*evaluate(MAPS[1][1],0)

if __name__=='__main__':
    run()
