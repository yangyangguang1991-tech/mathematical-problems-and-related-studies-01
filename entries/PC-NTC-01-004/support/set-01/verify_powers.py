"""Search odd a with both a/phi(a) and (a+2)/phi(a+2) above 2."""
from bisect import bisect_left
from math import prod,gcd,isqrt
from time import monotonic
from pathlib import Path
import sys,json
from odd_arithmetic import odd_primes,subset_residues

def starts(n,blocks,x,gap):
    basis=[]
    for b in blocks:
        d=n//b;basis.append((-gap*d*pow(d,-1,b))%n)
    mid=len(basis)//2
    right=sorted(subset_residues(basis[mid:],n))
    for l in subset_residues(basis[:mid],n):
        j=bisect_left(right,(1-l)%n)
        for h in range(len(right)):
            a=(l+right[(j+h)%len(right)])%n
            if not (1<=a<=x):break
            if a%2:yield a

def low_infinite(n,primes):
    # Decide I_infinity(n)<2 whenever the exact small factors and an Euler tail suffice.
    rem=n;num=den=1
    for p in primes:
        if p*p>rem:
            if rem>1:num*=rem;den*=rem-1
            return num<=2*den
        if rem%p==0:
            num*=p;den*=p-1
            while rem%p==0:rem//=p
    j=primes[-1];power=j+1;k=0
    while power<=rem:k+=1;power*=j+1
    return num*(j+1)**k<=2*den*j**k

def run(x,gap=2):
    if gap not in (2,4):
        raise ValueError("The certificate supports gaps 2 and 4 between odd starts.")
    pp=odd_primes(300000);small=odd_primes(1000);cap=x*(x+gap)
    stack=[];seen=crt=tc=0;undecided=set()
    def search(i,n,den):
        nonlocal seen,crt,tc
        seen+=1
        while n*pp[i]<=cap:
            j=i;cost=n;num=n;bot=den
            while cost*pp[j]<=cap:
                p=pp[j];cost*=p;num*=p;bot*=p-1;j+=1
            if num<=4*bot:break
            if n> x* (1<<max(0,len(stack)-5)) or n>4*den:
                assert n>x
                crt+=1
                for t in starts(n,stack,x,gap):
                    tc+=1
                    if not (low_infinite(t,small) or low_infinite(t+gap,small)):
                        undecided.add(t)
                return
            p=pp[i];stack.append(p);search(i+1,n*p,den*(p-1));stack.pop();i+=1
        # A sufficient final prefix must also be counted when no further prime fits.
        if n>4*den:
            assert n>x
            crt+=1
            for t in starts(n,stack,x,gap):
                tc+=1
                if not (low_infinite(t,small) or low_infinite(t+gap,small)):undecided.add(t)
    search(0,1,1)
    result=dict(X=x,nodes=seen,CRT=crt,tested=tc,unresolved=sorted(undecided))
    if gap!=2:result["gap"]=gap
    return result

if __name__=='__main__':
    from argparse import ArgumentParser
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("bound",type=int)
    parser.add_argument("output",type=Path,nargs="?")
    parser.add_argument("--gap",type=int,choices=[2,4],default=2)
    args=parser.parse_args()
    t=monotonic()
    res=run(args.bound,args.gap)
    print(res,monotonic()-t,flush=True)
    if args.output:
        args.output.write_text(json.dumps(res,indent=2)+'\n',encoding='utf8')
