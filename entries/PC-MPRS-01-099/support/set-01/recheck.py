"""Second enumeration, no prime-power divisibility filters.
Includes every allowed primitive (u,v),(p,q) within the analytic bounds.
"""
from fractions import Fraction as Q
from math import gcd, comb
from functools import lru_cache
from itertools import combinations
if not __debug__:raise RuntimeError('Assertions required')
@lru_cache(None)
def trace(u,v):
    t=[2,-u]
    for n in range(2,91):t.append(-u*t[-1]-v*v*t[-2])
    return t

def three():
    hit=[]
    for a in range(1,5):
        for d in range(1,5):
            b=a+d
            for p in range(2,2*b+1):
                for q in range(1,p):
                    if gcd(p,q)!=1:continue
                    y=Q(-p,q)
                    if b*(y**a-1)==a*(y**b-1):
                        hit.append((p,q,a,b))
    assert hit==[(2,1,1,3)]
    print('Affine reduction check',hit)
def tri():
    count=0;hits=[]
    for a in range(1,20):
     for b in range(a+1,a+20):
      for c in range(b+1,b+20):
        m=max(a,b-a,c-b)
        p=2
        while p**m<=3*c**3:
            for q in range(1,p):
                if gcd(p,q)!=1:continue
                y=Q(-p,q)
                u,v,w=y**a,y**b,y**c
                e,f,g=(u-1)/a,(v-u)/(b-a),(w-v)/(c-b)
                count+=1
                if (f-e)*(c-a)==(g-f)*b:hits.append((p,q,a,b,c))
            p+=1
    print('3+1 divided differences',count,hits)
    assert count==9560 and hits==[(3,1,1,2,4)]
def quad():
    count=0;hits=[]
    for C in range(1,19):
     for A in range(C,C+19):
      for B in range(2,19,2):
        t=A+B+C;m=max(B,C,A-C);s=t+B
        u=3
        while u**m<= 2**(m+2)*((A+B)*(B+C))**2:
            for v in range(1,(u+1)//2):
                if 2*v>=u or gcd(u,v)!=1:continue
                count+=1
                f=trace(u,v)
                J=lambda n:f[n]*v**(s-n)
                if A*C*(J(0)+J(s))-(A+B)*(B+C)*(J(B)+J(t))+B*t*(J(A+B)+J(C+B))==0:
                    hits.append((u,v,A,B,C))
            u+=1
    print('2+2 independent quadratic trace',count,hits)
    assert count==20418 and sorted(hits)==[(3,1,1,4,1),(3,1,2,2,1),(3,1,3,2,1),(4,1,1,2,1)]
    pat=lambda ns:tuple(y-x for x,y in zip(ns,ns[1:]))
    five=(0,1,3,5,6)
    pat3={ns for u,v,*abc in hits if u==3 for ns in [tuple(abc),tuple(abc[::-1])]}
    assert pat3=={pat(z)for z in combinations(five,4)}
    pat4={(1,2,1)}
    assert [z for z in combinations(range(7),5)if all(pat(r)in pat3 for r in combinations(z,4))]==[five]
    assert not any(all(pat(r)in pat4 for r in combinations(z,4))for z in combinations(range(7),5))
    print('Four-point to five-point extensions independently checked.')
def special():
    F=[0,1]
    for i in range(2,64):F.append(F[-1]+F[-2])
    C=[sum(F[i]*F[n-i]for i in range(n+1)) for n in range(60)]
    assert all(5*(C[n]-F[n])==n*(F[n+1]+F[n-1])-6*F[n]for n in range(60))
    B=[1,4,16,56]
    for i in range(4,60):B.append(4*B[i-1]-8*B[i-3]-4*B[i-4])
    W=[0,0,1]+[B[i]-4*B[i-1]for i in range(1,len(B))]
    assert W[:5]==[0,0,1,0,0]and all(W[i]==4*W[i-1]-8*W[i-3]-4*W[i-4]for i in range(4,len(W)))
    for X in range(1,26):
        z31=z22=0
        for i,j,k,l in combinations(range(1,X+1),4):
            a,b,c=j-i,k-i,l-i
            z31+=((a%2,b%2,c%2)in[(1,0,0),(0,1,1)]or(a%2,b%2,c%2)==(1,1,0) and c>a+b)
            z22+=((b-a)%2==0 and (a%2 or (c-b)%2))
        y31=y22=0
        for A in range(1,X):
         for B0 in range(1,X-A):
          for C0 in range(1,X-A-B0):
            w=X-A-B0-C0
            y31+=w*((A%2,B0%2,C0%2)in[(1,1,0),(0,1,0)]or ((A%2,B0%2,C0%2)==(1,0,1)and C0>A))
            y22+=w*(B0%2==0 and (A%2 or C0%2))
        assert (z31,z22)==(y31,y22)
    print('OEIS transformations, admissible four-point parity counts checked.')
if __name__=='__main__':
    three();tri();quad();special()
