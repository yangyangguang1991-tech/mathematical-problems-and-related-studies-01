"""Exact bivariate edges for first balanced mergers. No floating point operations."""
from collections import Counter
from pathlib import Path
from math import comb
import json,sys
def next_step(q,h,d,j):
    i=(j+d)%2
    a=h+i-j
    if a>=0:
        v=q**i*d+i-q**a*j
    else:
        a=1;v=1-q*d
    assert v%2==0
    return a,abs(v//2) if a==0 else v//2,2-i-j
def solve_tree(q,c,budget,even):
    # Explicit postorder stack. The mathematical bounds on homogeneous
    # runs rule out cycles once the odd self-loops have been removed.
    assert q>=3 and q%2 and c!=0 and budget>=0
    limit=2*q**budget if even else None
    cache={}
    def children(h,d,v):
        for j in (0,1):
            a,b,k=next_step(q,h,d,j)
            if even and not k and (a,b)==(h,d):continue
            yield a,b,v-(k if even else 2-k)
    start=(0,abs(c),2*budget)
    todo=[(start,False)]
    while todo:
        key,ready=todo.pop()
        if key in cache:continue
        h,d,v=key
        if v<h or (even and abs(d)>limit*3**v):
            cache[key]=()
            continue
        if h==0 and d==0:
            cache[key]=((0,0,1),) if v==0 else ()
            continue
        assert d
        if not ready:
            todo.append((key,True))
            todo.extend((x,False) for x in children(*key) if x not in cache)
            continue
        loop=int(even and h>0 and (q-2)*d==q**h-1 and not d%2)
        out=Counter()
        for x in children(*key):
            for t,u,w in cache[x]:out[t+1,u+loop]+=w
        cache[key]=tuple((t,u,w) for (t,u),w in sorted(out.items()))
    return cache[start]
def reduced(q,c,z):
    return solve_tree(q,c,z,True)
def odd_edge(q,c,k):
    return tuple((t,w) for t,_,w in solve_tree(q,c,k,False))
def expand(data,n):
    return sum(w*(comb(n-t+u-1,u-1) if u else int(n==t)) for t,u,w in data if n>=t)
def direct(q,c,n):
    out=Counter()
    for x in range(2**n):
        y=x+c;u=v=0
        for i in range(1,n+1):
            u+=x&1;v+=y&1
            x=(q*x+1)//2 if x&1 else x//2
            y=(q*y+1)//2 if y&1 else y//2
            if u==v and x==y:
                out[i,u]+=1;break
    assert all(v%2**(n-i)==0 for (i,h),v in out.items())
    return Counter({(i,h):v//2**(n-i) for (i,h),v in out.items()})
def word(s):
    h,d=0,1
    for i,j in enumerate(s):
        h,d,v=next_step(3,h,d,int(j))
        assert i==len(s)-1 or (h,d)!=(0,0)
    return h,d
def verify():
    assert word('11')==word('10101')==(0,1)
    assert word('001')==(0,0)
    for j in range(1,257):
        x=2**j-2+(j%2)*2**(j+1);y=x+1;u=v=0
        for t in range(1,j+3):
            u+=x&1;v+=y&1
            x=(3*x+1)//2 if x&1 else x//2
            y=(3*y+1)//2 if y&1 else y//2
            assert (x==y and u==v)==(t==j+2)
        assert x==(3**(j+j%2)-1)//4 and u==v==j
    assert reduced(3,1,2)==((3,1,1),)
    assert odd_edge(3,2**1100,0)==()
    cases=0;roots=0
    for q,c,n in [(3,1,17),(5,1,15),(7,1,15),(3,4,11),(5,-3,11),(9,7,10)]:
        raw=direct(q,c,n)
        roots+=2**n
        for z in range(8):
            row=reduced(q,c,z)
            for t in range(1,n+1):
                assert expand(row,t)==raw[t,t-z],(q,c,z,t,row)
                cases+=1
        for k in range(5):
            row=dict(odd_edge(q,c,k))
            for t in range(1,n+1):
                assert row.get(t,0)==raw[t,k]
                cases+=1
        if q==3 and c==1:
            a=[sum(v for (t,k),v in raw.items() if t==i) for i in range(2,n+1)]
            assert a==[0,1,1,2,2,3,4,6,11,19,34,60,106,190,341,623]
    print(json.dumps(dict(roots=roots,cases=cases,extreme=256)))
    for q in (3,5,7):
        for z in range(1,8):
            print(json.dumps(dict(q=q,c=1,z=z,terms=reduced(q,1,z)),separators=(',',':')))
        for k in range(1,5):
            print(json.dumps(dict(q=q,c=1,k=k,odd=odd_edge(q,1,k)),separators=(',',':')))
if __name__=='__main__':
    if len(sys.argv)==1:verify()
    else:
        q,c,z=map(int,sys.argv[1:4])
        print('length, number of loop sites, multiplicity')
        print(reduced(q,c,z))
        for n in map(int,sys.argv[4:]):print(n,expand(reduced(q,c,z),n))
