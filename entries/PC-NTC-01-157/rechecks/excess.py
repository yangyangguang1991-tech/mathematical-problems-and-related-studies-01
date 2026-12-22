"""Exact reverse graphs for the first six excesses. Python 3.11+."""
from pathlib import Path
from math import prod,isqrt
from collections import Counter,defaultdict
from functools import lru_cache
import json

def candidates(limit):
    data=json.loads(Path(__file__).with_name("indices.json").read_text(encoding="ascii"))
    @lru_cache(None)
    def verify(p):
        assert type(p) is int and p>=2
        if p<10000:
            assert not any(p%d==0 for d in range(2,isqrt(p)+1))
            return True
        a,parts=data["lucas"][str(p)]
        assert prod(parts)==p-1 and all(2<=u<p for u in parts)
        assert pow(a,p-1,p)==1
        for u in set(parts):
            assert verify(u) and pow(a,(p-1)//u,p)!=1
        return True
    for s in range(3,limit+1):
        factors=data["indices"][str(s)]
        assert prod(factors)==2**s-1
        assert all(verify(p) for p in factors)
        div=[1]
        for p,k in Counter(factors).items():
            div=[u*p**i for u in div for i in range(k+1)]
        for q in sorted(div):
            if q>=5:
                yield s,q

def graph(q,z,starts):
    powers=[1<<i for i in range(z+1)]
    places=defaultdict(list)
    for i,t in enumerate(powers):
        places[t%q].append(i)
    nodes={}
    todo=list(starts)
    while todo:
        state=todo.pop()
        if state in nodes:
            continue
        a,b,R=state
        out=[]
        for j in range(b+1):
            w=powers[j]-2*R
            for i in places.get(w%q,()):
                if i>a:break
                child=i,j,(powers[i]-w)//q
                out.append(child)
                if child not in nodes:todo.append(child)
        nodes[state]=out
    # Each nonconstant cycle would be a nontrivial periodic orbit
    # of the same strictly contracting affine map. Detect it as well.
    active=set()
    cache={}
    def count(v):
        if v in cache:
            return cache[v]
        assert v not in active
        active.add(v)
        loop=int(v in nodes[v])
        ways=Counter()
        if v[2]==1:
            ways[1,loop]+=1
        for w in nodes[v]:
            if w!=v:
                for (length,m),value in count(w).items():
                    ways[length+1,m+loop]+=value
        active.remove(v)
        cache[v]=ways
        return ways
    total=Counter()
    for v in starts:
        total.update(count(v))
    assert len(cache)==len(nodes)
    return total,len(nodes),sum(bool(x)for x in cache.values())

def layer(t,divs):
    start=defaultdict(list)
    for s,q in divs:
        m=q.bit_length()-1
        z=2*m+t
        if m<8*t+45 and m+1<=s<=z:
            a,b=z,z-s
            value=((1<<a)-(1<<b))//q
            start[q].extend([(a,b,value),(b,a,-value)])
    choices=states=valid=loops=0
    answer={}
    for q,values in sorted(start.items()):
        z=2*(q.bit_length()-1)+t
        ways,n,k=graph(q,z,values)
        choices+=len(values)
        states+=n
        valid+=k
        rows=[(d,r,v)for (d,r),v in sorted(ways.items()) if d>=3 or r]
        if rows:
            loops=max(loops,max(r for d,r,v in rows))
            answer[q]=rows
        if q==5 and t<=4:
            assert (n,k)==[(2,0),(4,0),(14,0),(52,4),(142,22)][t],(t,n,k)
    print("Excess",t,"multipliers",len(start),"initial",choices,
          "reachable",states,"productive",valid,"max loops",loops,flush=True)
    print("Multipliers with at least three odd steps",len(answer),*answer,flush=True)
    print("All (length, loops, multiplicity) lists",answer,flush=True)
    return answer

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    divs=list(candidates(173))
    for t in range(6):
        layer(t,divs)
if __name__=="__main__":
    main()
