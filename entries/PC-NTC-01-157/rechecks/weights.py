"""Exact bounds for the first three non-Mersenne multipliers under quadratic weighting."""
from math import gcd,isqrt
from collections import deque,Counter
from functools import lru_cache
from fractions import Fraction as F
S=2**48
root=(0,1)
target=(0,0)
def valid(q,h,d):
    return (h==0 and d>=0) or (h>0 and gcd(d,q)==1)
def forward(q,h,d,a):
    b=(a+d)%2
    g=h+b-a
    if g<0:
        return (1,(1-q*d)//2)
    y=((q*d if b else d)+b-a*q**g)//2
    return g,(y if g else abs(y))
def reverse(q,g,w):
    if not g:
        if not w:
            yield (1,1)
            return
        yield (0,2*w)
        if w%q==0:yield (0,2*w//q)
        for v in (1+2*w,1-2*w):
            if gcd(v,q)==1:yield (1,v)
    else:
        yield g,2*w
        yield g+1,2*w+q**g
        if (2*w-1)%q==0:
            k=(2*w-1)//q
            if g==1:yield (0,abs(k))
            elif gcd(k,q)==1:yield g-1,k
            v=k+q**(g-1)
            if gcd(v,q)==1:yield g,v

def Vfloor(q,h,d):
    if not d:return 0
    b=3*q**h if d>0 else 3
    if b>=abs(d):return S
    return isqrt(isqrt((S**4*b)//abs(d)))
def leaves(q,h,d,n):
    if not d:return 0
    if not n:return min(S,Vfloor(q,h,d)+1)
    return leaves(q,*forward(q,h,d,0),n-1)+leaves(q,*forward(q,h,d,1),n-1)
def reserve(q,K,h,d):
    return max(0,(64*Vfloor(q,h,d)-leaves(q,h,d,6))//(192*K))
def bound(q,K,u):
    num=sum(leaves(q,*root,i)<<(5-i) for i in range(6))
    return F(num+192*K*u.get(root,0),192*K*S)
def generate(q,K):
    @lru_cache(None)
    def slack(h,d):return reserve(q,K,h,d)
    u={target:S}
    todo=deque([target])
    while todo:
        state=todo.popleft()
        for h,d in reverse(q,*state):
            x=forward(q,h,d,0); y=forward(q,h,d,1)
            assert state in (x,y)
            need=(u.get(x,0)+u.get(y,0)-slack(h,d)+1)//2
            if need>u.get((h,d),0):
                u[h,d]=need
                todo.append((h,d))
    return [[h,d,c] for (h,d),c in sorted(u.items()) if c and (h or d)]
def verify(q,K,rows):
    assert q>=5 and q%2 and K>0 and type(K)==int
    u={target:S}
    for h,d,c in rows:
        assert all(type(x)==int for x in (h,d,c)) and valid(q,h,d)
        assert (h,d) not in u and 0<c<=S
        u[h,d]=c
    tested=set()
    for child in u:
        for h,d in reverse(q,*child):
            if (h,d) in tested:continue
            assert valid(q,h,d) and d
            x=forward(q,h,d,0);y=forward(q,h,d,1)
            assert child in (x,y)
            assert u.get(x,0)+u.get(y,0)<=2*u.get((h,d),0)+reserve(q,K,h,d)
            tested.add((h,d))
    return bound(q,K,u),len(tested)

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


def upper(q,K,depth):
    rows=generate(q,K)
    base,tests=verify(q,K,rows)
    u={(h,D):v for h,D,v in rows}
    u[0,0]=S
    def tree(h,D,j):
        if not D:
            return (K*S)<<j
        if not j:
            return min(S,Vfloor(q,h,D)+1)+K*u.get((h,D),0)
        return tree(*forward(q,h,D,0),j-1)+tree(*forward(q,h,D,1),j-1)
    val=F(q*tree(0,1,depth),K*S*(1<<depth))
    print(q,K,depth,len(rows),tests,(val*10**9).__ceil__(),flush=True)
    return val

params={9:(80,12),11:(160,16),13:(130,16),17:(120,16),21:(88,14),51:(120,20)}

def little():
    for q in range(5,64,2):
        if q&(q+1)==0:
            continue
        k,depth=params.get(q,(70,15))
        if q>5:bound=upper(q,q*k,depth)
        if q==5:
            u=generate(q,64)
            base,tests=verify(q,64,u)
            bound=5*base
            print(q,64,0,len(u),tests,(bound*10**9).__ceil__(),flush=True)
        assert q*bound < {21:F(12,5),51:F(13,10)}.get(q,F(1,2)),q
    for q,t in ((21,8),(51,11),(91,14)):
        assert count(q,t)["num"]==1
    for t in range(11,14):
        p=[(q*q*count(q,t)['num'],q) for q in (5,9,17,21,51)]
        print("Short order at",t,sorted(p,reverse=True))

def cdf(n,j):
    x=v=1
    for i in range(1,j+1):
        x=x*(n-i)//i
        v+=x
    return v

def cutoff(lo,hi):
    # 1+ceil(log2(lo*(lo/3)^e)) for odd lo.
    th=[]
    x,y=lo,1
    for e in range(100):
        n=1+(x//y).bit_length()
        assert (y<<(n-2))<x<=y<<(n-1)
        th.append(n)
        x*=lo
        y*=3
    scale=1<<68
    def estimate(t):
        ans=0
        for e,b in enumerate(th):
            n=max(t+1,b)
            value=cdf(n,e)
            ans+=1+((scale*value)>>n)
        return hi*hi*ans
    low,high=11,55
    while low+1<high:
        t=(low+high)//2
        if 100*estimate(t)<45*scale:high=t
        else:low=t
    assert 100*estimate(high)<45*scale
    return high

def middle():
    assert 8**5*3**4*100**5<5**5*65**4*14**5 and 114**5<2*100**5
    assert 2**34*5**100*1000<8**100
    total=active=states=0
    tt=Counter()
    for m in range(6,17):
        for lo in range((1<<m)+1,2<<m,1<<(m-5)):
            hi=lo+(1<<(m-5))-2
            t=cutoff(lo,hi)
            for q in range(lo,hi+1,2):
                if q&(q+1)==0:continue
                total+=1
                tt[t]+=1
                z=1
                for r in range(1,t-1):
                    z=(2*z)%q
                    if z==1:break
                else:continue
                active+=1
                row=count(q,t)
                states+=row['nodes']
                if row['num']:
                    print("Nonzero",q,t,r,row['num'],row['nodes'],flush=True)
                assert q*q*row['num']*25 < (14 if q==91 else 1)<<t,q
    print("Cutoffs",sorted(tt.items()))
    print("Checked",total,"active",active,"expansions",states,flush=True)
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions.")
    middle()
    little()
