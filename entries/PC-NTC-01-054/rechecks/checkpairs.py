"""Independent count using a uniform scale bound and direct row validation."""
from itertools import product
from fractions import Fraction as F
from math import gcd
from pathlib import Path

def shapes():
    shapes = {}
    for a in range(1,16):
        for b in range(a+1,16):
            if gcd(a,b)!=1:
                continue
            r,s = a+b,2*b-a
            D = max(F(r//3,r),F(s//3,s))
            if D < F(6,19):
                shapes[a,b] = D
    return shapes

def thin(scale, u, w, shape):
    c,d = shape
    extras = max(0,((scale-d)*w).__ceil__())
    if len({0,c%scale,d%scale})==3:
        extras = max(extras,(scale+6)//7)
    return u+(1-3*u)*F(extras,scale)<F(6,19)

def normal(a,b,c,d):
    return tuple(sorted([(a,b),(c,d)]))

def run():
    S = shapes()
    assert len(S)==32
    needed=set()
    for (a,b),(c,d) in product(S,S):
        if (a,b)>(c,d):
            continue
        x,y = S[a,b],S[c,d]
        if x==y==F(1,4):
            continue
        # 475*3 >= 19*15*5 covers the largest possible right side.
        A = [g for g in range(1,475) if thin(g,x,y,(c,d))]
        B = [h for h in range(1,475) if thin(h,y,x,(a,b))]
        for g,h in product(A,B):
            if gcd(g,h)!=1:
                continue
            r,t,s,v = g*a,g*b,h*c,h*d
            if len({r,t,t-r,s,v,v-s})==6:
                needed.add(normal(r,t,s,v))
    print("unordered necessary pairs",len(needed))
    given=set()
    worst = F(1)
    for line in Path(__file__).with_name("placements.dat").read_text().splitlines():
        a,b,c,d,n,*starts = map(int,line.split())
        assert 3<=n<=53
        used = [0]*n
        for base in starts:
            assert 0<=base<2*n
            for j in ((0,a,b) if base<n else (0,c,d)):
                used[(base+j)%n] += 1
        assert max(used)==1
        worst = min(worst,F(sum(used),3*n))
        given.add(normal(a,b,c,d))
    assert worst>=F(6,19)
    assert given<=needed and needed-given=={normal(*t) for t in
       [(3,5,4,12),(2,5,8,12),(1,7,4,9),(6,7,5,9)]}
    print("covered",len(given),"least verified density",worst)

if __name__=="__main__":
    run()
