"""Finite probability corollary. Standard library only."""
from math import isqrt
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
import json,sys

def move(q,h,D,a):
    b=(D+a)%2;g=h+b-a
    if g<0:return 1,(1-q*D)//2
    E=(q**b*D+b-a*q**g)//2
    return g, E if g else abs(E)

def count(q,T):
    curr={(0,1):1}
    numerator=0
    for t in range(T):
        nxt=Counter()
        for (h,D),n in curr.items():
            den=q**h if D>0 else 1
            if q*abs(D)>den<<(T-t):continue
            for a in (0,1):
                u=move(q,h,D,a)
                if u==(0,0):numerator+=n<<(T-t-1)
                elif t+1<T:nxt[u]+=n
        curr=nxt
    return numerator
def small(q):
    S=10**8
    curr={(0,1):1}
    for t in range(23):
        w=0
        for (h,D),n in curr.items():
            den=q**h if D>0 else 1
            new=S if q*abs(D)<=3*den else 1+isqrt(3*den*S*S//(q*abs(D)))
            w+=n*new
        if w*q*q<40*(S<<t):return [q,t,w]
        nxt=Counter()
        for (h,D),n in curr.items():
            if (h,D)==(0,0):nxt[(0,0)]+=2*n
            else:
                for a in (0,1):nxt[move(q,h,D,a)]+=n
        curr=nxt
    raise ValueError(q,w*q*q/(S<<t),len(curr))

def medium():
    S=10**8
    hard=[]
    short=0
    stats=Counter()
    for q in range(65,65536,2):
        if not q&(q+1):continue
        # 1/sqrt(2) + 1/sqrt(q) <= R/S
        R=2+isqrt(S*S//2)+isqrt(S*S//q)
        T=3*(q.bit_length()-1)-1
        while 2*q**3*R**(2*T)>=32**2*S**(2*T):T+=1
        stats[T]+=1
        i=1
        for r in range(1,T-1):
            i=(2*i)%q
            if i==1:break
        else:
            short+=1
            continue
        assert r<=T-2
        n=count(q,T)
        assert q*q*n<8<<T,(q,T,r,n)
        hard.append([q,T,r,n])
    assert len(hard)+short==32726
    return dict(skipped=short,direct=hard,cutoffs=sorted([x,y] for x,y in stats.items()))
def compute():
    return dict(small=[small(q)for q in range(9,63,2) if q&(q+1)],medium=medium())
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Do not disable assertions")
    d=compute()
    if sys.argv[1:]==["--output"]:print(json.dumps(d,indent=1))
    else:
        assert not sys.argv[1:]
        assert json.loads(Path(__file__).with_name("probcheck.json").read_text("utf8"))==d
        print("All finite probability checks passed")
