"""Totally real ratios, multiplicities 3+1. Exact exhaustive search.
Trial A: content-free endpoints and scaled Horner reduction.
Trial B: direct integer evaluation on a grid and exact divisibility.
Usage: python -B totally_real.py
"""
from math import gcd,isqrt
if not __debug__:raise RuntimeError("Run with assertions enabled.")
def binary_max(L,k):
    n=0
    m=L*L+1
    while m>n+1:
        t=(m+n)//2
        if t**k<=L*L:n=t
        else:m=t
    return n
def test1(f,p,q,r):
    # linear remainder u*X+v, multiplied by p at every Horner step
    u=v=0;z=1
    for t in f[::-1]:
        u,v,z=q*u+p*v,-r*u+z*t,p*z
    return u==v==0
def test2(f,p,q,r):
    # primitive quadratic divides f over Z. Cheap tests plus exact division.
    if sum(f)%(p-q+r): return False
    if sum(c*(2**i)for i,c in enumerate(f))%(4*p-2*q+r):return False
    t=f[:]
    for j in range(len(f)-1,1,-1):
        if t[j]%p:return False
        w=t[j]//p
        t[j-1]+=q*w;t[j-2]-=r*w
    return not(t[0] or t[1])
def run(method):
    assert 5**28>2**28*256*28**6 and 5*28**6>2*29**6
    count=tries=0;hit=[]
    for i in range(2,28,2):
     for j in range(1,28,2):
      for l in range(2,28,2):
        a,b,c=i,i+j,i+j+l
        k=max(i,j,l)
        count+=1
        A=j*l*(j+l); B=b*c*l; C=a*c*(c-a); D=a*b*j
        f=[0]*(c+1)
        f[0],f[a],f[b],f[c]=-A,B,C,-D
        L=A+B+C+D
        assert 27*L<=16*c**3
        if (5**k)>(2**k)*L**2:continue
        if method==1:
            m=binary_max(L,k)
            assert m**k<=L*L<(m+1)**k
            g=gcd(gcd(A,B),gcd(C,D))
            P=[x for x in range(1,min(m,D//g)+1)if (D//g)%x==0]
            R=[x for x in range(1,min(m,A//g)+1)if (A//g)%x==0]
            test=test1
        else:
            # Increase q until (q/2)^k > L^2. No content reduction.
            m=3
            while m**k<=2**k*L**2:m+=1
            P=[x for x in range(1,min(m,D)+1)if D%x==0]
            R=[x for x in range(1,min(m,A)+1)if A%x==0]
            test=test2
        for p in P:
         for r in R:
          for q in range(p+r+1,(2*m+2 if method==1 else m)):
            disc=q*q-4*p*r
            if gcd(p,q,r)>1 or isqrt(disc)**2==disc:continue
            tries+=1
            if test(f,p,q,r):hit.append((a,b,c,p,q,r))
    print('Trial',method,'gaps',count,'quadratics',tries,'hits (a,b,c,p,q,r)',hit)
    assert count==2366 and hit==[(2,3,5,1,3,1)]
if __name__=='__main__':
    run(1);run(2)
