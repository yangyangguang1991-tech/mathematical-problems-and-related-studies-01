"""Generate a finite witness for an upper bound on the GP covering density."""
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path





def smooth(n,primes):
    for p in primes:
        while n%p==0:n//=p
    return n==1


def direct_lines(M,nums,ps):
    idx={v:i for i,v in enumerate(nums)};out={}
    small=[n for n in nums if n<=isqrt(M)]
    perfect=[{i**k for i in range(1,isqrt(isqrt(M))+2) if i**k<=isqrt(M)} for k in range(2,isqrt(M).bit_length())]
    for a in small[1:]:
        for b in small:
            if b>=a:break
            if gcd(a,b)!=1 or any(a in s and b in s for s in perfect):continue
            for s in nums:
                if s*a*a>M*b*b:break
                if s%a==0 or s%(b*b):continue
                v=s;mask=0;seq=[]
                while v<=M:
                    assert v in idx;seq.append(v);mask|=1<<idx[v]
                    if v%b:break
                    v=v//b*a
                if len(seq)>=3:
                    assert mask not in out;out[mask]=[s,a,b]
    return out


def build(primes,M):
    nums=[n for n in range(1,M+1) if smooth(n,primes)];lines=direct_lines(M,nums,primes)
    density=prod(F(p-1,p) for p in primes);step=F(0);use=set();rows=[];best=None
    for i,s in enumerate(nums):
        nxt=(nums+[M+1])[i+1];remaining=(1<<(i+1))-1;chosen=[]
        while True:
            k,m=max((((mask&remaining).bit_count(),mask) for mask in lines),default=(0,0))
            if k<3:break
            chosen.append(m);remaining&=~m
        bonus=(i+1)-remaining.bit_count()-2*len(chosen)-sum(v%4==0 for v in nums[:i+1])
        if bonus>0:
            rows.append([s,nxt,bonus,chosen]);use.update(chosen)
            step+=F(bonus)*(F(1,s)-F(1,nxt))
        upper=F(3,8)-density*step/2
        # 1/e > 1000000/2718282, by the Taylor series with geometric remainder.
        if best is None and upper<F(10**6,2718282):best=[s,nxt,str(upper),float(upper)]
    used=sorted(use);ix={m:j for j,m in enumerate(used)}
    return dict(primes=primes,bound=M,smooth_count=len(nums),line_count=len(lines),used_lines=[lines[m] for m in used],rows=[[s,t,d,[ix[m] for m in g]] for s,t,d,g in rows],constant=str(upper),constant_decimal=float(upper),first_certified_interval=best)


def verify(cert):
    P=cert['primes'];M=cert['bound'];assert P[0]==2 and len(set(P))==len(P) and all(p>1 and all(p%d for d in range(2,isqrt(p)+1)) for p in P)
    nums=[n for n in range(1,M+1) if smooth(n,P)];assert len(nums)==cert['smooth_count']
    nxts=dict(zip(nums,nums[1:]+[M+1]));gain=F(0);prev=0
    for lo,hi,claimed,ids in cert['rows']:
        assert lo>=prev and hi==nxts[lo] and claimed>0 and len(ids)==len(set(ids));prev=hi;covered=set()
        for j in ids:
            s,a,b=cert['used_lines'][j];assert 1<=s<=lo and 1<=b<a and gcd(a,b)==1
            line=[];v=s
            while v<=lo:
                assert smooth(v,P);line.append(v)
                if v%b:break
                v=v//b*a
            assert len(set(line)-covered)>=3
            covered.update(line)
        base=sum(t<=lo and t%4==0 for t in nums)
        assert claimed==len(covered)-2*len(ids)-base
        gain+=claimed*(F(1,lo)-F(1,hi))
    bound=F(3,8)-prod(F(p-1,p) for p in P)*gain/2
    assert bound==F(cert['constant'])
    fact=1;partial=F(1)
    for k in range(1,13):fact*=k;partial+=F(1,fact)
    eupper=partial+F(1,fact*13)*F(14,13)
    assert bound*eupper<1 and eupper<F(2718282,10**6)
    assert len(nums) == 424 and len(cert["rows"]) == 398
    assert bound == F(9895362316082174489,26912379882655575000)
    assert bound*F(271969,100000)<1
    print(M,len(nums),len(cert['used_lines']),len(cert['rows']),bound)


if __name__ == '__main__':
    verify(build([2,3,5,7,11],6000))
