"""Generate and verify finite superharmonic certificates with integers only.
No run-time dependency on the earlier bundle. Python 3.10+.
"""
from math import gcd,isqrt
from collections import deque,Counter
from functools import lru_cache
from pathlib import Path
import json,sys
from fractions import Fraction as F
S=2**48
root=(0,1)
target=(0,0)
base=Path(__file__).parent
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
def scale(q):
    return {5:64,21:1024}.get(q,12*q)
def small():
    return [q for q in range(5,64,2) if q&(q+1)]
def pack(q,K):
    return dict(q=q,K=K,u=generate(q,K))
def check(row):
    q,K,rows=row['q'],row['K'],row['u']
    p,N=verify(q,K,rows)
    return dict(q=q,K=K,states=len(rows),tested=N,bound=str(p),times_q=str(q*p),
                q_bound_ceil_1e9=(q*p*10**9).__ceil__())
def dumps(row):
    return json.dumps(row,separators=(',',':'))
def main():
    if not __debug__:raise RuntimeError('Do not disable assertions')
    qs=small()
    path=base/'small.jsonl'
    if sys.argv[1:]==['--generate']:
        with path.open('w',encoding='ascii',newline='\n') as f:
            for q in qs:print(dumps(pack(q,scale(q))),file=f,flush=True)
    elif sys.argv[1:]:raise SystemExit('Expected --generate or no arguments')
    with path.open('r',encoding='ascii') as f:
        for q in qs:
            row=json.loads(next(f));assert row['q']==q
            cert=check(row)
            assert F(cert['times_q'])<(F(1,8) if q==21 else F(1,13)),cert
            print(dumps(cert),flush=True)
        assert not f.read().strip()
if __name__=='__main__':main()
