"""Projective tests for two and three occurrences of R4. Python 3.11+."""
from itertools import product
from math import isqrt,lcm
MAPS = [
    ((0, 10), (1,)),
    ((225,-600,-250,200,25), (-60,-8,20)),
    ((-1350,9900,-450,-6200,150,1100,50), (765,-102,-405,-4,51,10,5)),
    ((675,0,-350,0,75), (51,0,-22,0,3)),
    ((150,50), (11,5)),
    ((25,), (2,)),
]

PRIMES=[11,37,7,13,101,9901,41,271,9091,31,3541,27961,211,241,2161,61,333667,19,52579,238681,29611,181,73,137,3169,98641,239,4649,909091,43,1933,29,281,71,123551,127,2689,459691,7841,10837,23311,45613,226549,421,1009,851761,631,2521,131041,134401,110881]
TAIL=[4147571,17,113,337,3361,20161,8929]
TARGETS=[(1,1),(-1,1),(-11,5)]

def trim(a):
    while a and not a[-1]:
        a.pop()
    return a

def rem(a,b,p):
    a=trim(a[:])
    inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        k=len(a)-len(b)
        c=a[-1]*inv%p
        for j,x in enumerate(b):
            a[j+k]=(a[j+k]-c*x)%p
        trim(a)
    return a

def gcdpoly(a,b,p):
    while b:
        a,b=b,rem(a,b,p)
    return a

def has_root(h,p):
    if not h[-1]:
        return True  # infinity
    def product_mod(a,b):
        c=[0]*(len(a)+len(b))
        for j,x in enumerate(a):
            for k,y in enumerate(b):
                c[j+k]+=x*y
        return rem([x%p for x in c],h,p)
    a=[1]
    b=[0,1]
    n=p
    while n:
        if n%2:
            a=product_mod(a,b)
        b=product_mod(b,b)
        n//=2
    a.extend([0,0])
    a[1]=(a[1]-1)%p
    return len(gcdpoly(h,trim(a),p))>1

def prime_data(p):
    assert p>5 and all(p%d for d in range(2,isqrt(p)+1))
    a=[1]
    while a[-1]*10%p!=1:
        a.append(a[-1]*10%p)
    assert 5040%len(a)==0
    checks=[]
    for i in [1,2]:
        n,d=MAPS[i]
        assert n[-1]%p and len(gcdpoly([x%p for x in n],[x%p for x in d],p))==1
        scale=100 if i==1 else 1
        den=d+(0,)*(len(n)-len(d))
        # Coefficients of R4 applied after the specified power of R0.
        f=[(50*scale*x+150*y)%p for x,y in zip(n,den)]
        g=[(5*scale*x+11*y)%p for x,y in zip(n,den)]
        assert f[-1] or g[-1]
        cache={}
        if p<=40000:
            def table(f,g):
                ans=set()
                for z in range(p):
                    v=w=0
                    for x,y in zip(reversed(f),reversed(g)):
                        v=(v*z+x)%p
                        w=(w*z+y)%p
                    assert v or w
                    ans.add(v*pow(w,-1,p)%p if w else p)
                ans.add(f[-1]*pow(g[-1],-1,p)%p if g[-1] else p)
                return ans
            possible=table(f,g)
            checks.append(possible.__contains__)
        else:
            def test(z,f=f,g=g,cache=cache):
                if z not in cache:
                    h=g if z==p else [(x-z*y)%p for x,y in zip(f,g)]
                    cache[z]=has_root(h,p)
                return cache[z]
            checks.append(test)
    return a,checks

def sieve(j):
    groups={(b,i):[(0,)*j] for b in TARGETS for i in (1,2)}
    m=1
    for p in PRIMES+TAIL:
        a,checks=prime_data(p)
        d=len(a)
        new=lcm(m,d)
        for (b,i),rows in groups.items():
            keep=[]
            for row in rows:
                for lift in product(*(range(t,new,m) for t in row)):
                    u,v=b
                    for h in lift[:-1]:
                        v=v*a[h%d]%p
                        u,v=(11*u-150*v)%p,(50*v-5*u)%p
                    v=v*a[lift[-1]%d]%p
                    assert u or v
                    if checks[i-1](u*pow(v,-1,p)%p if v else p):
                        keep.append(lift)
            groups[b,i]=keep
        m=new
        if p==PRIMES[-1]:
            print('At modulus',m,[len(x) for x in groups.values()])
        if not any(groups.values()):
            print('R4 occurrences',j,'no survivors at modulus',m,'last prime',p,flush=True)
            return
    raise AssertionError(groups)

if __name__=='__main__':
    sieve(2)
    sieve(3)
