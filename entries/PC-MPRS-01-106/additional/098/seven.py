"""A rational Banach fixed point certificate for seven real zeros.
Python 3.10+ stdlib. The input consists of the rational decimals below.
The coefficient at x1 is exactly -21. See the note for the global zero bound.
"""
from fractions import Fraction as Q
from itertools import product
import sys
if not __debug__:raise RuntimeError("Run without -O.")
points=(0,3,5,16,20,51,61)
x0=list(map(Q,("""
55.4006737748956907839812058847738950703442
-133.1092461689463682657350351074126276250661
99.7085723940506774817538292226387325547220
0.9633209989148046134218178487407547986996
0.9386916252139182486456502121276662675788
0.8661435155837213254692197297137998306981
0.8368832484986838465174685521499101935734
""").split()))
rho=Q(1,10**19)
def system(x):
 c=[Q(-21)]+x[:3]; b=x[3:]
 v=[];J=[]
 for t in points:
  p=[a**t for a in b]
  v.append(sum(u*w for u,w in zip(p,c))-(-1)**t)
  J.append(p[1:]+[t*w*a**(t-1) if t else Q(0) for a,w in zip(b,c)])
 return v,J
def inv(A):
 n=len(A)
 a=[list(r)+[Q(i==j) for j in range(n)] for i,r in enumerate(A)]
 for j in range(n):
  k=next(i for i in range(j,n) if a[i][j])
  a[j],a[k]=a[k],a[j]
  a[j]=[x/a[j][j] for x in a[j]]
  for i in range(n):
   if i==j:continue
   z=a[i][j];a[i]=[x-z*y for x,y in zip(a[i],a[j])]
 return [row[n:] for row in a]
def norm(A):return max(sum(map(abs,row)) for row in A)
def verify():
 assert len(x0)==7 and max(map(abs,x0))+rho<140
 assert min(abs(x)for x in x0)>rho and x0[3]+rho<1
 assert all(b+2*rho<a for a,b in zip(x0[3:],x0[4:]))
 assert all(x*y>0 for x,y in zip(x0,[1,-1,1,1,1,1,1]))
 v,J=system(x0);T=inv(J)
 # Round the inverse to keep all final inequalities on small common denominators.
 L=10**20
 A=[[Q(round(t*L),L) for t in r]for r in T]
 R=[[Q(i==j)-sum(A[i][k]*J[k][j]for k in range(7))for j in range(7)]for i in range(7)]
 w=max(abs(sum(a*b for a,b in zip(row,v)))for row in A)
 # Per row: three mixed c,b derivatives twice, four pure b derivatives.
 H=6*61+4*140*61*60
 q=norm(R)+norm(A)*H*rho
 print('All comparisons exact. Decimal estimates printed for convenience only.')
 print('radius',float(rho),'max residual',float(max(map(abs,v))))
 print('||A||',float(norm(A)),'||I-AJ||',float(norm(R)),'||Av||',float(w))
 print('H',H,'contraction at most',float(q))
 assert norm(R)<Q(1,10**10) and norm(A)<10**10
 assert w<rho/4 and q<Q(1,4)
 assert w+q*rho<rho
 print('Unique nonsingular solution in the rational box. Certified indices:',*points)
 # Discrete signs in increasing order of modulus: +,-,+,-,- for u = B - (-1)^n.
 c=[1,-1,1,-1,-1];sig=[1,1,1,1,-1]
 V=lambda x:sum(a!=b for a,b in zip(x,x[1:]))
 caps=(V(c),V([a*b for a,b in zip(c,sig)]))
 assert caps==tuple(sum(t%2==r for t in points)for r in [0,1])==(3,4)
 print('Parity bounds attained:',caps)
if __name__=='__main__':verify()
