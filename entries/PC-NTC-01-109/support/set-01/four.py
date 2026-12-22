"""Exact certificates for order four over Q. Python 3.10+ standard library only."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations
from math import gcd, isqrt
from fractions import Fraction
if not __debug__:raise RuntimeError("Assertions required. Run without -O.")

def divs(n,r):
    return [p for p in range(1,n+1) if p**r<=n and n%p**r==0]

def triple():
    # Gaps a,b-a,c-b <=19, numerator p^a|A and denominator q^(c-b)|D.
    assert 2**20>81*20**3 and 2*20**3>21**3
    out=[];total=0;tried=0
    for da in range(1,20):
     for db in range(1,20):
      for dc in range(1,20):
        a,b,c=da,da+db,da+db+dc
        A,B,C,D=dc*db*(c-a),b*c*dc,a*c*(c-a),a*b*db
        k=max(da,db,dc)
        total+=1
        for p in range(2,200):
            if p**k>3*c**3:break
            if A%p**a:continue
            for q in range(1,p):
                if D%q**dc or gcd(p,q)!=1:continue
                tried+=1
                if -A*q**c+B*(-p)**a*q**(c-a)-C*(-p)**b*q**(c-b)+D*(-p)**c==0:
                    out.append((p,q,a,b,c))
        # p^k<=81*k^3, the cap 200 does not truncate the loop.
        assert 200**k>81*k**3
    print("3+1",total,"gap triples,",tried,"rational evaluations. (p,q,a,b,c):",out)
    assert out==[(3,1,1,2,4)]
    return out

@lru_cache(None)
def powers(u,v):
    # coordinates 1,r for r=v*w, r^2+u*r+v^2=0
    t=[(1,0)]
    for _ in range(108):
        a,b=t[-1]
        t.append((-v*v*b,a-u*b))
    return t
def vanishes(A,B,C,u,v):
    T=A+B+C
    P=A*C; M=(A+B)*(C+B); R=B*T
    h=[(0,P),(B,-M),(B+C,R),(B+A,R),(T,-M),(T+B,P)]
    pp=powers(u,v)
    return all(sum(c*v**(T+B-i)*pp[i][j] for i,c in h)==0 for j in (0,1))
def double():
    assert 5**19>2**19*144*19**4 and 5*19**4>2*20**4
    out=[];total=0;tried=0
    for B in range(2,19,2):
     for C in range(1,19):
      for E in range(19):
        A=C+E
        M=(A+B)*(C+B)
        k=max(B,C,E)
        total+=1
        # u^k <= 2^k * 4 M^2, v^B | AC.
        u=3
        while u**k<=2**k*4*M*M:
            for v in range(1,(u-1)//2+1):
                if (A*C)%v**B or gcd(u,v)!=1:continue
                tried+=1
                if vanishes(A,B,C,u,v):out.append((u,v,A,B,C))
            u+=1
    print("2+2",total,"oriented triples,",tried,"quadratic evaluations. (u,v,A,B,C):",out)
    assert sorted(out)==[(3,1,1,4,1),(3,1,2,2,1),(3,1,3,2,1),(4,1,1,2,1)]
    return out

def extend(out):
    # Intersect all four-subsets. Enlarge across both orientations.
    opts={(u,v,A,B,C) for u,v,A,B,C in out}|{(u,v,C,B,A) for u,v,A,B,C in out}
    out5=set()
    for u,v,A,B,C in opts:
        for y,w,b,c,d in opts:
            if (y,w,b,c)!=(u,v,B,C):continue
            ns=(0,A,A+B,A+B+C,A+B+C+d)
            if all((u,v,j-i,k-j,l-k) in opts for i,j,k,l in combinations(ns,4)):
                out5.add((u,v,ns))
    print("Five-point extensions:",sorted(out5))
    assert out5=={(3,1,(0,1,3,5,6))}
    return opts

def check_examples():
    def f(n):
        a,b=0,1
        for _ in range(abs(n)):a,b=b,a+b
        return -a if n<0 and n%2==0 else a
    def y(n):return n*(f(n-1)+f(n+1))-6*f(n)
    assert [i for i in range(-100,101) if y(i)==0]==[-3,-2,0,2,3]
    assert all(y(i+4)==2*y(i+3)+y(i+2)-2*y(i+1)-y(i) for i in range(-100,100))
    assert [i for i in range(-100,101) if 1-12*i+8*i*i==Fraction(-3)**i]==[0,1,2,4]
    print("Examples verified over [-100,100]. Global conclusions use the proof.")
if __name__=="__main__":
    triple()
    extend(double())
    check_examples()
