"""Exact departure laws and tests of the interval classification. Standard Python."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter
from math import gcd

def update(L,m,b,h,D,j):
    def step(x):
        if x%L==0:
            return x//L,0
        return (m*x-b+L-1)//L,1
    x,a=step(j)
    y,t=step(m**h*j+D)
    u=h+t-a
    if u<0:
        return -u,x-m**(-u)*y
    if not u:
        return 0,abs(y-x)
    return u,y-m**u*x

def canonical(L,m,c):
    @lru_cache(None)
    def returns(s,D):
        # Probability of merging at the next hit of level zero.
        if not s:
            return Q(D==0)
        if D<m**(s-1):
            return Q(0)
        return sum(returns(*update(L,m,0,s,D,j)) for j in range(L))/L

    @lru_cache(None)
    def polynomial(s,D):
        if abs(D)<2*m**s:
            q=returns(s,D)
            return {(0,0):q,(1,0):1-q}
        law=Counter()
        for j in range(L):
            z,e=update(L,m,0,s,D,j)
            for (part,power),mass in polynomial(z,e).items():
                law[part,power+int(s==0<z)]+=mass/L
        return dict(law)

    p=polynomial(0,abs(c))
    assert sum(p.values())==1 and min(p.values())>=0
    assert any(v>0 and j==1 for (j,k),v in p.items()) or c==0
    u=Q(2*L,L*(L-m-1)+1)
    mean=sum(v*(k+j*u) for (j,k),v in p.items())
    if c>0 and m*c<L:
        assert mean==(1+Q(m*(c-1),L))*u
    v=max(0,abs(c)-2)
    q=Q(m,L)
    n0=0
    while v*q**n0>=1:
        n0+=1
    n1=n0
    while v*q**n1>=Q(1,m**n0):
        n1+=1
    N=n0+n1+1
    n2=0
    while 2*m**N*q**n2>=1:
        n2+=1
    for (j,k),p0 in p.items():
        assert k<=(N+1)//2 and (p0*L**(N+n2+3)).denominator==1
    return {k:v for k,v in p.items() if v},mean

def threshold(L,m,b):
    R=L-m
    if m-1<=b<=R:
        tests=0
        for h in range(3):
            H=m**h
            for D in range(-H-3,H+4):
                if h==0 and D<0:
                    continue
                for j in range(L):
                    u,e=update(L,m,b,h,D,j)
                    if abs(D)<H:
                        assert abs(e)<m**u
                    else:
                        assert abs(e)<=abs(D)
                        if u>h:
                            assert L*(abs(e)-1)<=m*(abs(D)-1)
                    tests+=1
        return tests,0
    # Check self-return branches using the actual interval, including reflection.
    refl=b>L-m
    def next_step(s,D,j):
        if not refl:
            return update(L,m,b,s,D,j)
        u,d=update(L,m,b,s,-D,(-j)%L)
        return u,(-d if u else d)
    # Negating the two endpoints makes the oriented initial difference -1.
    if L==3:
        assert next_step(0,1,2)==(1,0)
        assert next_step(1,0,2)==(1,-1)
        assert next_step(1,-1,2)==(0,1)
        return 0,3
    a=min(b,L-1-b)
    s,D=next_step(0,1,L-1)
    assert (s,D)==(1,0)
    count=1
    while D>=-a:
        t,E=next_step(s,D,1)
        assert t==s and -m<E<D
        s,D=t,E
        count+=1
    j=(-pow(m,-1,L)*D)%L
    assert next_step(s,D,j)==(0,1)
    return 0,count+1

def noninterval(L):
    r=[(-2*j)%L for j in range(L)]
    r[r.index(L-1)]=-1
    r[L-2]=4-L
    r[L-1]=2-L
    assert max(map(abs,r))==L-2 and all(2*j+r[j]>1 and (2*j+r[j])%L==0 for j in range(1,L))
    def F(x):
        return ((2 if x%L else 1)*x+r[x%L])//L
    assert F(1)==F(2)
    # j=0, L-2, L-1 for the lower endpoint, with the common free tail chosen directly.
    x=L*((L-2)+L*(L-1))
    y=x+1
    s=0
    for j,level,offset in ((0,1,1),(L-2,1,2),(L-1,0,1)):
        assert x%L==j
        s+=int(y%L!=0)-int(x%L!=0)
        x,y=F(x),F(y)
        assert (s,y-2**s*x)==(level,offset)

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    for i,(a,b,c,q,u) in enumerate([(0,1,0,1,6),(4,9,14,27,Q(52,9)),
             (8,45,28,81,Q(158,27)),(38,45,160,243,Q(476,81)),
             (20,45,178,243,Q(512,81))],1):
        law,value=canonical(3,2,i)
        expected={(0,1):Q(a,q),(1,0):Q(b,q),(1,1):Q(c,q)}
        assert law=={k:v for k,v in expected.items() if v} and value==u
        print("Distance",i,"mean",value)
    for i,ans in [(6,Q(1420,243)),(9,Q(4262,729)),(27,Q(12958,2187))]:
        assert canonical(3,2,i)[1]==ans
    for L in range(9,202,2):
        noninterval(L)
    print("Noninterval examples",len(range(9,202,2)))
    counts=transitions=loops=intervals=0
    for L in range(3,22):
        for m in range(2,(L+1)//2+1):
            if gcd(L,m)>1:
                continue
            for c in range(1,51):
                canonical(L,m,c)
                counts+=1
            for b in range(L):
                tests,length=threshold(L,m,b)
                transitions+=tests
                loops+=int(length>0)
                intervals+=1
    print("Canonical offsets",counts)
    print("Intervals, bounded-region transitions, repeatable words",intervals,transitions,loops)

if __name__=="__main__":
    main()
