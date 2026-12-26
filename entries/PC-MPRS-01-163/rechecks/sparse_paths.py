"""Test the boundary argument and the exact digit formulas for the sparse construction."""
from collections import Counter
from itertools import combinations, product
from math import gcd
if not __debug__:
    raise SystemExit('Use ordinary Python without -O.')

models = seeds = 0
for L in range(4,50):
    for b in range(1,L//2):
        s = 2*b+1
        for c in range(1,s+1):
            m = L+c
            r = L-s-(b-1)*c
            if gcd(m,L)>1 or not 1<=r<=c:
                continue
            if any(z%c==0 for z in range(s-2*c+1,s-2*c+2*r)):
                continue
            delta = sorted(pow(m,-1,L)*j%L for j in range(s))
            assert max([L-delta[-1]]+[y-x for x,y in zip(delta,delta[1:])])==b+1
            models += 1
            for width in range(0,2+(s-1)//c):
                for phase in range(L):
                    pts = []
                    for z in range(width+s):
                        j = (phase-m*z)%L
                        if j<s:
                            pts.append((m*z+j-phase)//L)
                    assert pts and pts[-1]-pts[0]>width
                    assert all(0<y-x<=s for x,y in zip(pts,pts[1:]))
                    seeds += 1
assert 17**13<14**14
print('Boundary cases and seed intervals',models,seeds)

def prog(xs):
    seq = sorted(xs)
    return any(a+d in xs and a+2*d in xs and a+3*d in xs
               for a,b in combinations(seq,2) for d in (b-a,))

def trial(L,m,h,X,n,I,V):
    def ceil(u):
        return -((-u)//L)
    def step(x,i):
        j = (-m*(x-i))%L
        return (m*(x-i)+j)//L,j
    T = len(I)**(h-1)*len(V)
    Y = X
    for _ in range(h-1):
        Y = ceil(m*Y)
    seen = set()
    raw = good = proxy = 0
    signatures = [Counter() for _ in range(1<<(2*h+1))]
    for a in product(*([I]*(h-1)+[V])):
        x,other = X,X+L**(h-1)
        path = []
        for t,i in enumerate(a[:-1],1):
            x,j = step(x,i)
            other,w = step(other,i)
            assert j==w and other-x==m**t*L**(h-1-t)
            if m==L+1 and j==i:
                proxy+=1
                j=i+1
            path.extend((i,j))
        v = a[-1]
        floor,b = divmod(n+L*v,m)
        u = x-Y-floor
        path.extend((v,b,u))
        assert m*(x-u)+b-L*v==m*Y+n
        assert (m*Y+n)%L or (step(x,u)[1]==b%L and m*Y+n==L*(step(x,u)[0]-v)+(b//L)*L)
        signature = tuple(path)
        raw += 1
        assert signature not in seen
        seen.add(signature)
        if min(path)<1 or max(path)>=L or len(set(path))!=len(path) or prog(set(path)):
            continue
        good += 1
        # Every intersection pattern, using only restrictions in the same position.
        for mask,cnt in enumerate(signatures):
            pair = [(mask>>(2*j))&3 for j in range(h)]
            selected = tuple(y for j,y in enumerate(path) if mask>>j&1)
            cnt[selected]+=1
            bound = 1
            for j,fixed in enumerate(pair):
                if not fixed:
                    bound *= len(V if j==h-1 else I)
            if mask>>(2*h) and 1 not in pair and 2 not in pair and 0 in pair:
                bound //= len(I if pair[-1] else V)
                bound *= 1 if pair[-1] else 2
            assert cnt[selected]<=bound
    assert raw==T and good
    print('L m h, tuples, retained, proxy uses',L,m,h,raw,good,proxy)

for L,c,h,x in [(503,1,2,0),(503,2,2,11),(509,1,3,0),(509,3,3,-17),(521,4,3,211)]:
    m=L+c
    trial(L,m,h,x,-m*m+13,range(7,13),range(202,212))
