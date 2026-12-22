"""Exact integer checks. All CRT data are regenerated locally. Python 3.9+."""
from math import gcd
import sys,json

def val(n,p):
    assert n>0
    e=0
    while n%p==0:
        n//=p
        e+=1
    return e

def params(a):
    assert a>=2 and gcd(a,10) in (2,5)
    h=gcd(a,10)
    p=10//h
    c=val(a**4-1,5) if p==5 else val(a*a-1,2)-1
    return p,h,c

def idem(p,n):
    w=(10//p)**n
    return w*pow(w,-1,p**n)

def word(a,m):
    p,h,c=params(a)
    s=m+c
    assert m>=2 and 10**m*val(a,h)>=2*s
    R=s-int(p==2)
    n=s+R+3
    mod=10**n
    x,y,z=(pow(a,10**(m+i),mod) for i in range(3))
    e=idem(p,n)
    L=10**s
    assert (x-e)%L==0 and (y-x)%L==0 and (y-x)%(L*p)!=0
    C0=(x-e)//L
    C1=(y-e)//(10*L)
    C2=(z-e)//(100*L)
    D=(y-x)//L
    assert (C1-C2)%10**(R+1)==0
    for diff in (C0-C1,D-9*C1):
        assert diff%10**R==0 and diff%10**(R+1)!=0
    return p,s,R,x,y,e,C1%10**(R+1)

def test(a,m):
    p,s,R,x,y,e,C=word(a,m)
    result=[]
    for k in range(1,R):
        b=10**k
        D=9*C
        start=(-C*10)%b
        rho=D%b
        assert rho and b//gcd(C,b)==p**k
        u=e%(10**s*b)//10**s
        carry=int((u-start)%b<rho)
        digit=(y//(10**s*b)-x//(10**s*b))%10
        assert digit==(D//b+carry)%10
        result.append(carry)
    return result

def columns(a,k,m):
    p,h,c=params(a)
    N=p**k
    assert m+c-int(p==2)>=k+1
    n=m+c+k
    A=idem(p,n)
    def xi(j):return (p**j*A//10**n)%p
    v=[test(a**t,m)[k-1] for t in range(1,N) if t%p]
    target=p-1-xi(1) if k==1 else (N-N//p)//2+xi(k-1)-xi(k)
    assert sum(v)==target
    return (a,k,m,len(v),target)

def sample(a,count):
    # CRT for all positions in one computation. The last two columns are
    # evaluated on every full window, from m=2 through m=count+1.
    p,h,c=params(a)
    n=count+c+4
    e=idem(p,n)
    assert e%p**n==1 and e%h**n==0
    if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
    d=str(e).zfill(n)[::-1]
    C=word(a,3)[-1]%1000
    out=[]
    for k in (1,2):
        b=10**k
        rho=9*C%b
        ref=9*C//b%10
        f=[]
        for m in range(2,count+2):
            s=m+c
            block=int(d[s:s+k][::-1])
            value=int((block+C)%b>=b-rho)
            if m<102:
                assert value==test(a,m)[k-1]
            f.append(value)
        out.append(dict(a=a,k=k,values=[ref,(ref+1)%10],length=[rho,b],
                     carry_count={str(j):sum(f[:j]) for j in (100,1000,10000,count)}))
    return out

def main():
    starts=[2,4,5,6,8,12,14,15,18,24,25,26,35,45,55,65,75,125,126,255,256,625,624,2**10,5**10]
    nt=nc=0
    for a in starts:
        for m in range(2,14):
            nc+=len(test(a,m))
            p,h,c=params(a)
            C=word(a,m)[-1]
            for t in [1,2,3,4,5,8,10,12,25,40,100]:
                q,s,R,_,_,_,c2=word(a**t,m)
                v=val(t,p)
                assert c+v==s-m and q==p
                b=10**(m+c-int(p==2)+1)
                assert (c2*h**v-C*(t//p**v))%b==0
                assert (c2*10**v-t*C)%b==0
                nt+=1
    vertical=[rec for a in [5,2,15] for rec in sample(a,50000)]
    horizontal=[columns(a,k,m) for a in [2,5,6,15] for k in range(1,5 if a%2==0 else 8) for m in (8,10,14)]
    return dict(base_cases=len(starts),power_tests=nt,digit_tests=nc,columns=horizontal,heights_2_to_50001=vertical)
if __name__=='__main__':print(json.dumps(main(),indent=2))
