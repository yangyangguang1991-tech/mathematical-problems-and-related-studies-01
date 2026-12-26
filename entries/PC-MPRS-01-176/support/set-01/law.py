"""Arithmetic checks of the local kernel and illustrative height samples.
No random number generator, network, external programs, or floating-point path decisions.
Use --long for 64 to 4096 binary digit examples.
"""
import hashlib, json, sys
from collections import Counter,deque
from fractions import Fraction
def step(x,p):
    y,z=divmod(x,3)
    if not p:
        if z==1:return 4*y+2,1,1
        return 2*y+(z==2),0,0
    return 2*y+(z==2),int(z==0),0

def height_direct(x):
    # Backtrack to a white winner. Only input >1 may use a black step.
    h=0
    while x>1:
        if x%3!=1:
            h+=1
            x=(2*x)//3
        else:
            b=2*x+1
            h+=1
            while b%3==0:
                b=(b//3)*2
                h+=1
            x=b-(b%3==1)
    return h

def tables(k=10):
    q=3**k
    levels=[0]+[height_direct(n) for n in range(1,q)]
    # Batch k trits per affine transition, including a pending pair.
    tab=[]
    for p0 in (0,1):
        row=[]
        for n in range(q):
            x,p,d=n,p0,0
            for j in range(1,k+1):
                x,p,eta=step(x,p)
                d+=eta
                assert not (p0==0 and d>(j+1)//2)
                assert abs(x*3**j-(n<<(j+d)))<=14*3**j
            row.append((x,p,k+d))
        tab.append(row)
    def calc(n):
        p=h=0
        while n>=q:
            hi,lo=divmod(n,q)
            a,p,cost=tab[p][lo]
            n=a+(hi<<cost)
            h+=cost
        assert n>=1+p
        return h+(min(levels[n-1],levels[n]) if p else levels[n])
    return calc

def checks(calc):
    # Exact parity-pattern law over complete residue systems.
    nums={}
    for j in range(1,11):
        q=3**j
        freq=Counter()
        for x in range(q):
            p=mask=d=0
            for _ in range(j):
                x,P,eta=step(x,p)
                assert eta==(1-p)*P
                p=P
                mask=mask*2+p
                d+=eta
            freq[mask]+=1
        assert len(freq)==2**j
        assert all(v==2**(j-k.bit_count()) for k,v in freq.items())
        nums[j]=q
    v=Fraction()
    for p in range(2):
        vals=[]
        for x in range(3):
            a,P,eta=step(x,p)
            vals.append(Fraction(eta)-Fraction(P-p,3)-Fraction(2,9))
        assert sum(vals)==0
        v+=Fraction(2-p,3)*sum(y*y for y in vals)/3
    assert v==Fraction(2,27)
    for n in range(1,300001):
        assert height_direct(n)==calc(n)
    return dict(complete_residue_counts=nums,variance=str(v),batch_matches=300000)

def sample(calc):
    out=[]
    for bits,count in [(64,16384),(256,16384),(1024,8192),(4096,4096)]:
        raw=hashlib.shake_256(('A358838-Gauss-v1/'+str(bits)).encode()).digest(count*bits//8)
        seq=[]
        for i in range(count):
            n=int.from_bytes(raw[i*bits//8:(i+1)*bits//8],'big')+1
            h=calc(n)
            if i<100:assert h==height_direct(n)
            seq.append(h)
        out.append(dict(bits=bits,count=count,input_sha256=hashlib.sha256(raw).hexdigest(),
                        total=sum(seq),total_squared=sum(h*h for h in seq),
                        histogram=dict(sorted(Counter(seq).items()))))
    return out

if __name__=='__main__':
    if not __debug__:raise RuntimeError("Do not use -O")
    calc=tables()
    data=checks(calc)
    if '--long' in sys.argv:data['samples']=sample(calc)
    print(json.dumps(data,indent=1))
