"""Finite checks for the exact period-100 corrections and multinomial arguments."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import factorial
import json
B=(0,1,2,3,2,3,4,1,2)
L=(6,9,6,7,8,9,4,7,0,5,6,3,2,7,4,3,4,5,0,7)
f=[F(b,20)+(F(1,50) if d%2==0 else 0)+F(1,450) for d,b in enumerate(B,1)]
def correction(n):
 t=(n+1)//10;m=(n+1)//50
 return tuple(n//20*b+L[:n%20].count(d)+((t+5-(10-d)//2)//5 if d%2==0 else 0)+F(m,9)-n*f[d-1] for d,b in enumerate(B,1))
for n in range(1000): assert correction(n)==correction(n+100)
A=[0]*9;lim=25000
def direct(n):
 p=10
 while True:
  v=sum(pow(n+i,n,p) for i in (0,1,2))%p
  if v:break
  p*=10
 while v%10==0:v//=10
 return v%10
for n in range(1,lim+1):
 A[direct(n)-1]+=1
 m=(n+1)//50; digs=[int(x) for x in str(m)]; delta=correction(n%100)
 for i in range(8):
  assert A[i+1]-A[i] - n*(f[i+1]-f[i])==digs.count(8-i)+delta[i+1]-delta[i]
r=4; counts=Counter()
for arr in product(range(10),repeat=r):counts[tuple(arr.count(d) for d in range(8,0,-1))]+=1
for v,n in counts.items():
 k0=r-sum(v);den=factorial(k0)
 for z in v:den*=factorial(z)
 assert n==factorial(r)*2**k0//den
means=[sum(n*v[i] for v,n in counts.items())*F(1,10**r) for i in range(8)]
for i,j in product(range(8),repeat=2):
 cov=sum(n*(v[i]-means[i])*(v[j]-means[j]) for v,n in counts.items())/10**r
 assert cov==r*(F(int(i==j),10)-F(1,100))
for T,r in [(501,0),(7298,1),(56913,2),(501049,3)]:
 counts2=Counter(((n+1)//50)%10**r for n in range(1,T+1));assert all(abs(F(counts2[x],T)-F(1,10**r))<=F(50,T) for x in range(10**r))
print(json.dumps({'periodic_remainder_period':100,'exact_pair_counts_checked_for_all_N_to':lim,'independent_digits_in_multinomial_control':4,'type_vectors':len(counts),'words':sum(counts.values()),'means_per_4_positions':[str(x) for x in means],'residue_test_T':[501,7298,56913,501049],'max_gap_error':str(max(abs(row[i+1]-row[i]) for row in map(correction,range(100)) for i in range(8)))},indent=2))
