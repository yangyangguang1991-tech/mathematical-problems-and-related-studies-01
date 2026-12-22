"""Small exact calculations accompanying the covering spectrum."""
from fractions import Fraction as Q
from math import gcd, isqrt
from collections import Counter

def constants():
    pi2=Q(22,7)**2
    assert sum(Q(1,n*n) for n in range(1,6))==Q(5269,3600)
    assert 3*Q(5269,3600)/pi2>Q(4,9)
    assert 40/(9*pi2)>Q(4,9)
    upper=Q(4,9)-(Q(1,49)+Q(1,147)-Q(2,225))/3
    lower=Q(27,8)*(Q(5,4)+Q(5,6)/25)
    assert upper==Q(14498,33075) and lower==Q(693,160)
    assert lower/pi2==Q(33957,77440)>upper
    print("rational comparisons",upper,lower,lower/pi2)

def triples():
    # Constant and radical coefficients in Q(sqrt(2)).
    def multiply(z,w):
        a,b=z
        c,d=w
        return a*c+2*b*d,a*d+b*c
    points=set()
    for x,expected in [(Q(1),(16,40,142)),(Q(1,2),(8,92,1583))]:
        n=x*x-2
        h=-3*n/(2*x)
        t=tuple(16*y for y in (x,x+h,x+3*h-h**3/n))
        assert t==expected and not points.intersection(t)
        points.update(t)
        u,v,w=[(y,16) for y in t]
        assert multiply(multiply(v,v),v)==multiply(multiply(u,u),w)
        print("quadratic example",expected)
    # alpha^2=3 alpha+1. Multiplication by alpha-2 on a+b*alpha.
    p=(0,1)
    for goal in [(1,1),(-1,2),(4,1)]:
        a,b=p
        p=(b-2*a,a+b)
        assert p==goal
    assert [abs(j*j+3*j-1) for j in (0,2,3)]==[1,9,17]
    print("one exceptional triple",p)

def samples(X):
    R=[1]*(X+1)
    for s in range(2,isqrt(X)+1):
        for m in range(s*s,X+1,s*s):
            R[m]=s
    cases=total=shared=0
    for b in range(2,39):
        for h in range(1,b):
            if gcd(b,h)>1:
                continue
            cases+=1
            groups=Counter()
            for m in range(h,X+1,b):
                j=R[m]
                groups[m//(j*j),j%b]+=1
            bound=sum(x//2 for x in groups.values())
            roots=set()
            mids=Counter()
            for j in range(1,isqrt(X)+1-b):
                if gcd(j,b)>1 or (j-1)//b%2:
                    continue
                f=j*(j+b)
                v=h*pow(j*j,-1,b)%b
                for w in range(v,X//((j+b)**2)+1,b):
                    if R[w]!=1:
                        continue
                    u,y,z=w*j*j,w*f,w*(j+b)**2
                    assert R[u]==j and R[z]==j+b and y*y==u*z
                    assert u%b==h and y%b==h and z%b==h
                    assert u not in roots and z not in roots
                    roots.update((u,z))
                    mids[y]+=1
            assert len(roots)==2*bound and sum(mids.values())==bound
            total+=bound
            shared+=sum(c for y,c in mids.items() if c>1 or y in roots)
    print("cutoff, classes, endpoint pairs, pairs with a middle collision",X,cases,total,shared)

if __name__=="__main__":
    constants()
    triples()
    samples(48000)
