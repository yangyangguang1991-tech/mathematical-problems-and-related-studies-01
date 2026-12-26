"""A constructive interval and direct shortest-path verification."""
import json

def step(x,p):
    r=x%3
    if p:
        return ((2*x - {0:0,1:2,2:1}[r])//3, r==0, 0)
    if r==1:
        return ((4*x+2)//3, True, 1)
    return (2*x//3, False, 0)

def v3(x):
    assert x>0
    s=0
    while x%3==0:
        s+=1
        x//=3
    return s

def height(x):
    # Separate implementation of Ruget's original winner rule.
    h=0
    while x!=1:
        if x%3==1:
            z,e=(2*x+1)//3,0
            while z%3==0:
                z//=3
                e+=1
            x=2*x+(pow(2,e+1,3)*z%3==2)
        else:
            x=2*x//3
        h+=1
    return h

def check_heights(limit):
    # Independent shortest paths up to max height. All beads at distance h
    # have been found before the next layer is expanded.
    seen={1}
    frontier={1}
    left=limit-1
    n=0
    while left:
        frontier={y for x in frontier for y in ((3*x+1)//2,x//2)
                  if y>0 and y not in seen}
        seen.update(frontier)
        left-=sum(x<=limit for x in frontier)
        n+=1
    # Recompute the BFS to check all distances layer by layer.
    seen={1}
    frontier={1}
    for h in range(1,n+1):
        frontier={y for x in frontier for y in ((3*x+1)//2,x//2)
                  if y>0 and y not in seen}
        seen.update(frontier)
        for x in frontier:
            if x<=limit:
                assert height(x)==h
    return n

def witness(L):
    k=r=0
    mod=1
    vals={(i,0,False) for i in range(L)}
    def advance(s,*watched):
        nonlocal k,r,mod,vals
        def move(t):
            b,d,p=t
            y,q,g=step(b+(s<<(k+d)),p)
            return y,d+g,q
        vals={move(t) for t in vals}
        result=tuple(move(t) for t in watched)
        r+=s*mod
        mod*=3
        k+=1
        return result
    def nextdigit(t,z):
        b,d,p=t
        return (z-b)*pow(2,k+d,3)%3
    def avoid(a,b):
        return next(s for s in range(3)
                    if s!=nextdigit(a,0 if a[2] else 1)
                    and s!=nextdigit(b,0 if b[2] else 1))
    # This example uses deterministic pairwise compression only.
    # The factor 30 in start makes stopping at 1 irrelevant.
    t=0
    while 8**t*L>9**t:
        t+=1
    for _ in range(2*t):
        advance(0)
    after=len(vals)
    while len(vals)>1:
        seq=sorted(vals,key=lambda q:(q[1],q[0],q[2]))
        a,b=min(zip(seq,seq[1:]),key=lambda z:z[1][1]-z[0][1])
        old_k=k
        diff=b[1]-a[1]
        a,b=advance(avoid(a,b),a,b)
        while a[1]<b[1]:
            d=b[1]-a[1]
            e=b[0]-(a[0]<<d)
            if ((1<<d)+e)%3!=1:
                a,b=advance(nextdigit(a,1),a,b)
                a,b=advance(avoid(a,b),a,b)
            else:
                z=e+(d%2)
                m=v3(d)
                target=0 if z%(3**(m+2)) else 2
                a,b=advance(nextdigit(a,target),a,b)
        assert a[1]==b[1] and not a[2] and not b[2]
        a,b=sorted([a,b])
        assert b[0]-a[0]<=30
        while b[0]-a[0]>=2:
            a,b=advance(avoid(a,b),a,b)
        if b[0]-a[0]==1:
            x=(15-a[0])*pow(1<<(k+a[1]),-1,27)%27
            for _ in range(3):
                a,b=advance(x%3,a,b)
                x//=3
        assert a==b
        assert 2*(k-old_k)<=26+7*diff
    b,d,p=next(iter(vals))
    assert not p
    start=30*mod+r
    final=b+(30<<(k+d))
    h=k+d+height(final)
    assert all(height(start+i)==h for i in range(L))
    return dict(length=L,positions_after_initial_compression=after,rounds=k,
                black_rounds=d,start=str(start),height=h,
                common_endpoint=str(final))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    result = witness(1024)
    assert result["height"] == 1484
    print(json.dumps({"bfs_maximum":check_heights(1000), "example":result}, indent=2))
