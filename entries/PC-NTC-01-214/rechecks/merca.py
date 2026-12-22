"""Direct comparisons for the seven divisibility questions. No density extrapolation."""
from math import isqrt, gcd
from collections import Counter
if not __debug__:
    raise SystemExit("Enable assertions.")

N=1000001
spf=[0]*(N+1)
for i in range(2,isqrt(N)+1):
    if spf[i]==0:
        for j in range(i*i,N+1,i):
            if spf[j]==0:
                spf[j]=i
def fac(n):
    data={}
    while n>1:
        p=spf[n] or n
        data[p]=data.get(p,0)+1
        n//=p
    return data
def tau(n):
    z=1
    for e in fac(n).values():
        z*=e+1
    return z
def ok(r,M,p):
    return M%p==0 and M%(p*p)!=0 and (p%8!=r or pow(M//p,(p-1)//2,p)==p-1)
def test(r):
    passed=0
    for p in range(3,110,2):
        if spf[p]:
            continue
        count=0
        for b in range(p*p):
            M=8*b+r
            allowed=ok(r,M,p)
            count+=allowed
            # Check direct terms with a smallest-prime-factor table.
            if p<=23:
                assert not allowed or all(tau(8*p*p*j+M)%4==0 for j in range(64))
                if not allowed:
                    assert any(tau(8*p*p*j+M)%4 for j in range(220))
                passed+=1
        assert count==(p-1)//(2 if r==p%8 else 1)
        if p==109:
            print("Cardinality at 109",r,count)
    print("Representatives through prime 23",r,passed)
    hits=Counter()
    for M in range(r,N+1,8):
        f=fac(M)
        b=M//8
        ways=sum(ok(r,M,p) and b<p*p for p in f)
        # Count using the cofactor with the p condition written in the opposite order.
        other=0
        for p in f:
            j=M//p
            if j>=8*p or j%p==0:
                continue
            if j%8!=1 or pow(j,(p-1)//2,p)!=1:
                other+=1
        assert ways==other
        assert not ways or tau(M)%4==0
        if tau(M)%4==0 and not (r==3 and b==3):
            hits[ways]+=1
        assert not ways or b!=3 or r!=3
    print("Missing, single, multiple",r,hits[0],hits[1],sum(v for k,v in hits.items() if k>=2))
for r in (1,3,5,7):test(r)

assert tau(125)==4 and tau(325)==6
assert tau(3**7)==8 and tau(3)==2 and tau(9)==3
assert all(tau(12*i+3)%2==tau(15*i+2)%2==0 for i in range(2000))
# Search for a norm with a bounded denominator, testing both signs.
for n in range(-500,501):
    m=8*n+1
    norm=all(p%8 in (1,7) or e%2==0 for p,e in fac(abs(m)).items())
    brute=any(isqrt(m+8*y*y)**2==m+8*y*y for y in range(256) if m+8*y*y>0)
    assert norm==brute
    assert norm or tau(abs(m))%4==0
print("Norm checks",1001)
