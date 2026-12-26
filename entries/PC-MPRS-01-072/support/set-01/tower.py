"""Check the tower differences and ordinary power examples. Only the Python standard library is used."""
import json
from math import gcd
from functools import lru_cache

def factors(m):
    p=2
    while p*p<=m:
        if m%p==0:
            a=0
            while m%p==0:a+=1;m//=p
            yield p,a
        p+=1 if p==2 else 2
    if m>1:yield m,1

def v2(x):
    return (x&-x).bit_length()-1

@lru_cache(None)
def tower(b,h,w):
    z=1
    mod=b**w
    for _ in range(h):z=pow(b-1,z,mod)
    return z

def direct(b,r,m,k):
    if k==0:k=r
    z=(tower(b,m+k,m+r)-tower(b,m,m+r))%b**(m+r)
    assert z%b**m==0
    return z//b**m

def params(b,r):
    assert b>=2 and b%2==0 and r>=1
    if b==2:return dict(start=0,mul=0,period=1)
    n=b**r
    u=1-pow(b-1,2*b**(r-1),2*n*n)
    assert u%(2*n)==0
    mu=(-tower(b,r,r)*(u//(2*n)))%n
    e=v2(b)
    B=b if e>=2 else b//2
    M=n//2 if e>=2 else B**r
    assert gcd(mu,M)==1 and pow(mu,B**(r-1),M)==1
    per=B**(r-1)
    for p,a in factors(B):
        while per%p==0 and pow(mu,per//p,M)==1:per//=p
        assert per%p or pow(mu,per//p,M)!=1
    assert r==1 or ((per==B**(r-1))==(b%9!=0 and e!=2))
    return dict(start=0 if (b,r)==(6,2) else r-1,mul=mu,period=per)

def get(b,r,m,k=1):
    """U_m, with k=0 denoting the infinite gap (eventual residue)."""
    assert m>=0 and k>=0
    if b==2:return 0
    a=params(b,r)
    i=a['start']
    if m<i:return direct(b,r,m,k)
    return (direct(b,r,i,k)*pow(a['mul'],m-i,b**r))%b**r

def powers():
    def val(n,p):
        i=0
        assert n>0
        while n%p==0:i+=1;n//=p
        return i
    count=0
    for a in range(2,501):
        if a%10==0:continue
        cs={}
        if a%2:cs[2]=val(a*a-1,2)-1
        if a%5:cs[5]=val(a**4-1,5)
        c=min(cs.values())
        z=min(2*v-c-int(p==2) for p,v in cs.items())
        mod=10**48
        prev=0
        for i in range(2,11):
            s=i+c
            assert all(10**i*val(a,p)>=2*s for p in (2,5) if p not in cs)
            assert s+z+i+2<48
            x=pow(a,10**i,mod)
            y=pow(a,10**(i+1),mod)
            diff=(y-x)%mod
            assert val(diff,10)==s
            d=diff//10**s
            if i>2:
                assert val((d-prev)%10**(48-s),10)==i-1+z
                count+=1
            if i==2:first=d
            for j in range(1,3+z):
                h=10**(s+j-1)
                low=first//10**(j-1)
                assert (y//h-x//h-low)%10 in range(1+(j>1))
            prev=d
    return count

def run():
    pairs=tests=barriers=0
    for b in range(2,202,2):
        for r in range(1,9):
            a=params(b,r)
            pairs+=1
            i=a['start']
            for k in (1,2,3,0):
                for m in range(2*r+4):
                    t=direct(b,r,m,k)
                    assert get(b,r,m,k)==t and (t+2)%b==0
                    tests+=1
                if i>0:
                    assert (direct(b,r,i,k)-a['mul']*direct(b,r,i-1,k))%b**r!=0
                    barriers+=1
        tower.cache_clear()
    examples={str(b):[params(b,r) for r in range(1,6)] for b in (4,6,8,10,12,18)}
    assert [get(6,2,m) for m in range(6)]==[4,16,28,4,16,28]
    assert {get(10,2,m) for m in range(1,6)}=={8,28,48,68,88}
    return dict(power_checks=powers(),parameters=pairs,tests=tests,barriers=barriers,examples=examples)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    print(json.dumps(run(),indent=2))
