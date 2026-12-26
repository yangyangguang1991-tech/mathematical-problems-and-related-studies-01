"""Offline, exact checks for complete-graph zeros and the partition bound (Python 3.10+).
Optional --profile uses floating-point only for illustrations; no proof depends on it."""
from fractions import Fraction as F
from math import comb,gcd,prod,factorial,log,exp,lgamma,pi
from functools import reduce
from itertools import product
import argparse,json
def require(x):
    if not x: raise ArithmeticError("verification failed")
def reliability(N):
    rows=[[],[1]]
    for n in range(2,N+1):
        a=[1]+[0]*(n*(n-1)//2)
        for j in range(1,n):
            for k,c in enumerate(rows[j]):
                a[j*(n-j)+k]-=comb(n-1,j-1)*c
        rows.append(a)
    return rows
def remove_one(a,n):
    a=a[:]
    for _ in range(n-1):
        b=[];s=0
        for x in a:s+=x;b.append(s)
        require(b.pop()==0);a=b
    return a
def schur(a,r):
    d=len(a)-1
    f=[v*r.numerator**j*r.denominator**(d-j) for j,v in enumerate(a)]
    rows=[]
    while len(f)>1:
        d=len(f)-1;b=f[-1];c=f[0]
        require(b*b!=c*c)
        rows.append((d,b*b>c*c))
        u=[b*f[j]-c*f[d-j] for j in range(1,d+1)]
        g=reduce(gcd,u);f=[v//g for v in u]
    N=0
    for d,pos in reversed(rows):N=N+1 if pos else d-1-N
    return N,''.join('+' if v else '-' for d,v in rows)
def bernstein(a,r):
    d=len(a)-1
    return [sum(a[j]*(-r)**j*comb(d-j,k-j) for j in range(k+1)) for k in range(d+1)]
def graph_checks():
    r=F(23,40);p=reliability(6);rr=[]
    for n,num in [(4,515763),(5,569254),(6,571469)]:
        h=remove_one(p[n],n)
        inner,outer=[schur(h,F(q,10**6)) for q in [num,num+1]]
        require(inner[0]==0 and outer[0]==2 and min(bernstein(h,r))>0)
        rr.append(dict(n=n,reduced=h,bracket_ppm=[num,num+1],count_signs=[inner,outer],real_exclusion_min=str(min(bernstein(h,r)))))
    M=[F(0),F(1)]
    for n in range(2,9):M.append(1+sum(comb(n-1,j-1)*M[j]*r**(j*(n-j)) for j in range(1,n)))
    tail=F(16,5)*(9*r**8+2**8*r**14)
    require(max(M)<F(16,5) and max(M[7:9])<2 and tail<F(698,1000))
    r5=F(13,25);v=1-F(5,48)-10*r5**6-20*r5**7-30*r5**8-60*r5**9-24*r5**10
    require(v>F(13,100))
    return dict(schur=rr,majorants_times_1000_round_up=[-(-m.numerator*1000//m.denominator) for m in M[2:]],tail=str(tail),fifth_realpart=str(v))
def N(k):return k*(k-1)//2
def partition_num(n,a,b):
    # b**N(n) times the sum over nontrivial partitions; all arithmetic is integral.
    O=[1]; powersA={j:a**j for j in {k*(s-k) for s in range(1,n+1) for k in range(1,s+1)}};powersB=[b**N(k) for k in range(n+1)]
    for s in range(1,n):
        O.append(sum(comb(s,k)*powersA[k*(s-k)]*powersB[k]*O[s-k] for k in range(1,s+1)))
    return sum(comb(n-1,k-1)*powersA[k*(n-k)]*powersB[k]*O[n-k] for k in range(1,n))
def explicit(n,r):
    ans=F(0)
    def rec(sizes):
        nonlocal ans
        if sum(sizes)==n:
            if len(sizes)>1:ans+=factorial(len(sizes)-1)*r**(N(n)-sum(N(i) for i in sizes))
            return
        for j in range(len(sizes)):sizes[j]+=1;rec(sizes);sizes[j]-=1
        sizes.append(1);rec(sizes);sizes.pop()
    rec([1]);return ans
def threshold(n,bits=32):
    b=2**bits;lo=0;hi=b;target=b**N(n)
    while hi-lo>1:
        a=(lo+hi)//2;y=partition_num(n,a,b)
        if y==target:return [a,a,b]
        if y<target:lo=a
        else:hi=a
    require(partition_num(n,lo,b)<target<partition_num(n,hi,b))
    return [lo,hi,b]
def profile(n,x):
    l=log(2);c=-2*(1+log(l));a=1+2*l;b=log(2*pi)+(1+l)*c
    tau=(2*log(n)+c)/n+(a*log(n)+b+x)/n**2
    lg=[lgamma(i+1) for i in range(n+1)]
    def lse(vals):
        m=max(vals);return m+log(sum(exp(y-m) for y in vals))
    o=[0.]
    for j in range(1,n):
        o.append(lse([lg[j]-lg[k]-lg[j-k]-tau*k*(j-k)+o[j-k] for k in range(1,j+1)]))
    return exp(lse([lg[n-1]-lg[k-1]-lg[n-k]-tau*k*(n-k)+o[n-k] for k in range(1,n)]))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--profile',action='store_true');args=ap.parse_args()
    z=graph_checks()
    for n in range(2,8):
        for r in [F(0),F(1,3),F(2,3),F(1)]:require(explicit(n,r)==F(partition_num(n,r.numerator,r.denominator),r.denominator**N(n)))
    z['independent_partition_comparisons']=24
    z['dyadic_threshold_brackets']={n:threshold(n) for n in [3,4,8,16,32]}
    if args.profile:z['illustration_only']={n:[profile(n,x) for x in [-2,0,2]] for n in [64,256,1024]}
    print(json.dumps(z,indent=2))
