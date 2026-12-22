"""Compute first hits for odd multipliers with exact rational pruning bounds."""
from collections import Counter
from fractions import Fraction
from first_hits import next_step,direct
import sys,json

def prefix(q,c,T):
    assert q>=5 and q%2==1 and c and T>=0
    paths=Counter({(0,abs(c)):1})
    accepted=Counter()
    width=expanded=0
    for t in range(T):
        if not paths: break
        new=Counter()
        for (h,d),mult in paths.items():
            if q*abs(d)>((q**h if d>0 else 1)<<(T-t)):continue
            expanded+=1
            for j in (0,1):
                a,b,_=next_step(q,h,d,j)
                if a==b==0:accepted[t+1]+=mult
                elif t+1<T:new[a,b]+=mult
        width=max(width,len(new))
        paths=new
    numer=sum(w<<(T-t) for t,w in accepted.items())
    return numer,dict(accepted),expanded,width

def enclosure(q,c,T):
    numer,first,expanded,width=prefix(q,c,T)
    # Conservative dyadic estimate (1-1/4096)^4096 < 1/2.
    bits=T//2 if q.bit_length()>=65 else T//(4096*6)
    lo=Fraction(numer,1<<T)
    hi=min(Fraction(1),lo+Fraction(1,1<<bits))
    return dict(q=q,c=c,T=T,first=first,numerator=numer,expanded=expanded,
                max_before_pruning=width,lower=str(lo),upper=str(hi))

def verify():
    assert 119**4>2*100**4 and 7*8095**4>3*10000**4
    assert 4096*(20000-11900-8095)>20000 and 3*91**4>2*100**4
    assert 2**3*10**8<13**8 and (13*64+10)**2<2*640**2
    count=0
    for q in (5,7,9,11,15,21,25,31):
        for c in (1,-1,2,5,12,-29,2**80+7):
            T=13
            raw=direct(q,c,T)
            num,ans,_,_=prefix(q,c,T)
            cmp=Counter()
            for (t,k),w in raw.items():cmp[t]+=w
            assert ans==dict(cmp)
            count+=2**T
    print(json.dumps(dict(direct_roots=count,examples=56)))
    for q in (5,7,25,29,31):
        n=30 if q<=7 else 36
        v=enclosure(q,1,n)
        assert v['numerator']=={5:6394013,7:116121365,25:0,29:0,31:1183098547}[q]
        print(json.dumps(v,separators=(',',':')))
    for j in (5,6,7,8,9,10,12,16,20,24,32,40,64,65,80,100,128):
        q=2**j-1
        T=3*j+2
        v=enclosure(q,1,T)
        assert {t:k for t,k in v['first'].items() if t<=3*j-2}=={j+1:1,2*j:1,2*j+1:1}
        print(json.dumps(v,separators=(',',':')))
if __name__=='__main__':
    if len(sys.argv)==1:verify()
    else:print(json.dumps(enclosure(*map(int,sys.argv[1:4])),indent=2))
