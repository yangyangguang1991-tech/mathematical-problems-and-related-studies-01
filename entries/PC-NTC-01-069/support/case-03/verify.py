"""Run the independent finite checks. Standard library only; no network."""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
import random,json
def strip(x):
 assert x
 while x%10==0:x//=10
 return x
def raw(n,k):
 h=k;Q=10**k
 while True:
  M=10**h;v=sum(pow(n+i,n,M) for i in range(3))%M
  if v:
   t=v;z=0
   while t%10==0:t//=10;z+=1
   if h>=z+k:return t%Q
   h=z+k
  else:h+=k
def finite_core(n,k):
 Q=10**k;P=Q*Q;r=n%P
 if (n+1)%Q==0:return None
 if n<2*k:return raw(n,k)
 nr=P+r;v=sum(pow(r+i,nr,P) for i in range(3))%P
 return strip(v)%Q
def predicted(n,k):
 Q=10**k
 if (n+1)%Q:return finite_core(n,k)
 return Q-strip(2*((n+1)//Q))%Q
def analytic_C(M,e,k):
 Q=10**k;C=0;X=M
 while X:
  C+=X//Q+int(X%Q>=e);X//=10
 return C
rows=[]
for k in (1,2,3):
 Q=10**k;P=Q*Q;cipher=Counter()
 for j in range(P):
  a=finite_core(P+j,k)
  if a is not None:cipher[a]+=1
 nums={d:9*cipher[d]+18*(d%2==0)+2 for d in range(1,Q) if d%10}
 assert all(v%9==2 for v in nums.values()) and sum(nums.values())==9*P
 sig=sha256(json.dumps(nums,sort_keys=True,separators=(',',':')).encode()).hexdigest()
 rows.append({'k':k,'core_period':P,'core_mass':sum(cipher.values()),'allowed_blocks':len(nums),'numerator_hash':sig,'frequency_denominator':9*P,'first_19_numerators':list(nums.items())[:19]})
 # Sum of exact C for all blocks equals M. Direct counting of D_k(s) for prefix.
 for M in (0,1,99,7654):
  v=Counter(strip(s)%Q for s in range(1,M+1));assert all(v[d]==analytic_C(M,d,k) for d in nums)
 # Exact prefix count uses the actual finite prefix and first-period core (then periodic).
 core=Counter();true=Counter()
 for n in range(1,5201):
  d=raw(n,k);assert predicted(n,k)==d;true[d]+=1
  if (n+1)%Q:core[finite_core(n,k)]+=1
  if n in (1,99,1001,5200):
   T=(n+1)//Q;M=T//5
   for a in nums:
    e=Q-a
    b=(T+Q//2-e//2)//(Q//2) if e%2==0 else 0
    assert true[a]==core[a]+b+analytic_C(M,e,k)
rng=random.Random(18367); cases=0
for k in range(1,10):
 Q=10**k
 for j in range(150):
  t=rng.randrange(1,10**7);n=rng.choice([Q*t-1,5*Q*t-1,(Q//2)*(t|1)-1,rng.randrange(1,10**18)])
  if n>0:assert predicted(n,k)==raw(n,k);cases+=n>0
def l1(n):return predicted(n,1)
def factors(L):
 H=10
 while 50*H<L:H*=10
 P=50*H;base=[l1(n) if n%P!=P-1 else 0 for n in range(1,P+1)]
 # The entry for n=P-1 is the only hole.
 assert base.count(0)==1
 cyc=bytes(base*2);freq=Counter()
 for i in range(P):
  w=cyc[i:i+L];j=w.find(b'\0')
  if j<0:freq[w]+=9
  else:
   for z in range(1,10):freq[w[:j]+bytes([z])+w[j+1:]]+=1
 assert sum(freq.values())==9*P and len(freq)<=P+8*L
 # Exact circular multiset from independent modular sums.
 circle=bytes(raw(n,1) for n in range(1,9*P+1));buf=circle+circle[:L-1]
 assert Counter(buf[i:i+L] for i in range(9*P))==freq
 return {'length':L,'P':P,'different_words':len(freq),'min_numerator':min(freq.values()),'max_numerator':max(freq.values()),'hash':sha256(b''.join(w+b':'+str(n).encode()+b';' for w,n in sorted(freq.items()))).hexdigest()}
facs=[factors(z) for z in (1,2,3,7,20,49,50,51,99,100,499,500,501,711)]
print(json.dumps({'individual_blocks':rows,'deep_and_ordinary_crosschecks':cases,'contiguous_factors':facs},indent=2))

