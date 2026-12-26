"""Integer and rational checks for intermediate q, the nine witnesses,
and strict descent of normalized probabilities at Mersenne multipliers.
"""
from collections import Counter
from math import isqrt
from pathlib import Path
from fractions import Fraction as F
import sys,json
from small import forward,check,dumps,pack
base=Path(__file__).parent

def count(q,T):
    # A level-t state with q*z > 2**(T-t) cannot be absorbed by T.
    layer=Counter({(0,1):1})
    first=Counter()
    expansions=0
    for t in range(T):
        nxt=Counter()
        for (h,d),c in layer.items():
            if q!=3 and q*abs(d) > ((q**h if d>0 else 1)<<(T-t)):continue
            expansions+=1
            for a in range(2):
                u=forward(q,h,d,a)
                if u==(0,0):first[t+1]+=c
                elif t+1<T:nxt[u]+=c
        layer=nxt
    total=sum(x<<(T-t) for t,x in first.items())
    return dict(q=q,T=T,num=total,first=sorted(first.items()),nodes=expansions)

def band(q):
    assert q>=65
    return F(5,6) if q<256 else F(4,5) if q<1024 else F(3,4)
def prefix_test(q,T):
    # Either find order r<T or certify r>=T.
    residue=1
    for r in range(1,T):
        residue=(2*residue)%q
        if residue==1:
            return r, (T-r)*32*q<2**r
    return T,True
def medium():
    total=covered=0;hard=[]
    for q in range(65,2**16,2):
        if (q & (q+1))==0:continue
        total+=1
        z=band(q)
        # 1/sqrt(2) < 17/24.
        assert z>F(17,24) and (z-F(17,24))**2*q>=1
        T=1
        while 1152*q*z**(2*T)>=1:T+=1
        r,ok=prefix_test(q,T)
        if ok:
            covered+=1
        else:
            b=count(q,T); b['r']=r
            assert 32*q*b['num']<2**T
            hard.append(b)
    assert total==32726 and len(hard)==58
    return dict(total=total,by_order=covered,extra=len(hard),counts=hard)

def verify21():
    witnesses=[[8,176,2,305],[10,707,2,305],[12,784,3,1775],[14,3139,3,1775],[14,13808,4,163916],[16,45328,4,134516],[16,55235,4,163916],[17,60539,4,89828],[17,128304,4,190376]]
    for i,(n,x,k,v) in enumerate(witnesses):
        assert 0<=x<1<<n
        for m,y,_,_ in witnesses[:i]:assert (x-y)%(2**min(n,m))
        y=x+1;a=b=0
        for t in range(n):
            a+=x%2;b+=y%2
            x=(21*x+1)//2 if x%2 else x//2
            y=(21*y+1)//2 if y%2 else y//2
            assert (x==y and a==b)==(t==n-1)
        assert a==b==k and v==x
    w=sum(2**(17-n) for n,*rest in witnesses)
    assert w==694 and 9*21*w>2**17
    return witnesses
def low(N):
    return F((N-1)*(N+3),2*N*N)
def radius(q):
    # Certified upwards square-root rounding.
    D=100000
    z=F(isqrt(D*D//2)+1+isqrt(D*D//q)+1,D)
    assert q>=63 and z<1
    return z
def higher():
    for j in range(6,20):
        N=2**j;q=N-1;rho=radius(q)
        difference=low(N//2)-low(N)
        T=1
        # Target at most two thirds of the available gap in the tail.
        while 2*q*rho**(2*T) >= (F(2,3)*difference)**2:T+=1
        b=count(q,T)
        g=low(N//2)-F(q*b['num'],2**T)
        assert g>0 and 2*q*rho**(2*T)<g*g, (j,T,g, b)
        b.update(j=j,rho=str(rho),gap=str(g))
        yield b
def pairs(regenerate=False):
    path=base/'mersenne.jsonl'
    keys=[(7,12),(15,512),(31,1024)]
    if regenerate:
        path.write_text(''.join(dumps(pack(q,K))+'\n' for q,K in keys),encoding='ascii',newline='\n')
    rows=path.read_text('ascii').splitlines()
    assert len(rows)==len(keys)
    for (q,K),line in zip(keys,rows):
        entry=json.loads(line)
        assert entry['q']==q and entry['K']==K
        result=check(entry)
        if q==7:
            three=count(3,12)
            assert three['num']==1476 and F(result['times_q'])<F(3*three['num'],2**12)
            assert F(result['bound'])<F(3,16)
            result['three']=three
        else:
            assert F(result['times_q'])<low((q+1)//2)
        yield result
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    print(dumps(dict(witnesses=verify21())),flush=True)
    assert count(5,7)['num']==0 and count(3,4)['num']==3
    print(dumps(medium()),flush=True)
    for row in pairs('--generate' in sys.argv):print(dumps(row),flush=True)
    for row in higher():print(dumps(row),flush=True)
