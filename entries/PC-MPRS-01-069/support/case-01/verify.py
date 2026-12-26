"""Offline check. Direct positive modular powers are independent of the valuation formula."""
from fractions import Fraction as F
import json,hashlib,random
from pathlib import Path
def lnz(x):
 assert x>0
 while x%10==0:x//=10
 return x%10
def raw(n):
 m=10
 while True:
  v=sum(pow(n+a,n,m) for a in (0,1,2))%m
  if v:return lnz(v)
  m*=10
table=[6,9,6,7,8,9,4,7,0,5,6,3,2,7,4,3,4,5,0,7]
base=[table.count(d) for d in range(1,10)]
def closed(N):
 T=(N+1)//10;M=T//5;dig=list(map(int,str(M)));out=[]
 for d in range(1,10):
  e=10-d;p=N//20*base[d-1]+table[:N%20].count(d)
  b=0 if e%2 else (T+5-e//2)//5
  c=(M-sum(dig))//9+sum(v>=e for v in dig)
  out.append(p+b+c)
 return out
fre=[F(b,20)+F(1,450)+(F(1,50) if d%2==0 else F(0)) for d,b in enumerate(base,1)]
assert [int(f*900) for f in fre]==[2,65,92,155,92,155,182,65,92] and sum(fre)==1
assert closed(0)==[0]*9
h=hashlib.sha256(); A=[0]*9; N=1_000_000;prefixes=[]
for n in range(1,N+1):
 d=raw(n)
 if n<=8192:
  assert lnz(sum((n+a)**n for a in (0,1,2)))==d
 assert d==(10-lnz(2*((n+1)//10)) if n%10==9 else table[(n-1)%20])
 A[d-1]+=1;h.update(bytes([d]))
 if n<=2048 or n%1000==0:
  assert closed(n)==A
  if n in (1000,10000,100000,1000000):prefixes.append([n,A.copy()])
# Random huge positions: the increment of the exact formula crosses the modular digit.
rng=random.Random(64529)
for i in range(1200):
 n=rng.randrange(1,10**22)*10**rng.randrange(0,20)-1
 if n<1:continue
 a,b=closed(n-1),closed(n);exp=raw(n);assert [v-u for u,v in zip(a,b)]==[int(i==exp) for i in range(1,10)]
for k in (1,2,7,29,87):
 M=int('8'*k);assert 9*closed(50*M-1)[0]-M==-8*k
 M=int('9'*k);assert 9*closed(50*M-1)[0]==M
for a in range(1,9):
 v=[9*int(a>=10-d)-a for d in range(1,10)];assert sum(v)==0
 assert [v[i+1]-v[i] for i in range(8)]==[9*int(a==8-i) for i in range(8)]
report={'direct_full_integer_positions':8192,'direct_modular_positions':N,'sha256_raw_digit_bytes':h.hexdigest(),'examples':prefixes,'exact_prefixes_checked':2048+1000-2,'random_large_positions_attempted':1200,'fractions':[str(f) for f in fre],'numerators_over_900':[int(x*900) for x in fre],'pure_8_and_9_lengths':[1,2,7,29,87]}
print(json.dumps(report,indent=2))
