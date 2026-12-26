"""Deterministic integer experiments. Run with Python >= 3.9 from any directory."""
from pathlib import Path
from collections import Counter,deque
import sys,math,hashlib,json
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent/'base'))
from law import step,tables,height_direct

def graph(stop):
    # A breadth-first search without a height cutoff or vertex ceiling.
    seen={1:0}
    q=deque([1])
    remaining=stop-1
    while remaining:
        x=q.popleft()
        for y in ((3*x+1)//2,x//2):
            if y and y not in seen:
                seen[y]=1+seen[x]
                q.append(y)
                remaining-=int(y<=stop)
    return [0]+[seen[z] for z in range(1,stop+1)]

def finite(calc):
    n=1024
    h=graph(n)
    assert h==[0]+[calc(z) for z in range(1,n+1)]
    increments=0
    for y in range(1,n+1):
        for d in range(10):
            assert calc(y<<d)<=1+calc(y<<(d+1))
            increments+=1
    rows=[]
    for j in range(1,11):
        for p0 in (0,1):
            pairs=Counter()
            for x in range(3**j):
                y,p,d=x,p0,0
                for _ in range(j):
                    y,p,a=step(y,p)
                    d+=a
                pairs[d,y%(1<<(d+j))]+=1
                assert abs(3**j*y-(x<<(j+d)))<=14*3**j
            assert all((count<<(d+j))<=30*3**j for (d,_),count in pairs.items())
            rows.append([j,p0,len(pairs),max(count<<(d+j) for (d,_),count in pairs.items()),3**j])
    return dict(bfs=n,downward_inequalities=increments,prefix_max_numerators=rows)

def experiment(calc,bits,count):
    # Thresholds use integer m = sqrt(bits)/4 or its multiples.
    root=math.isqrt(bits)
    indices=[0,root//4,root//2,root,root*2]
    raw=hashlib.shake_256(('A358838-meeting-v1/'+str(bits)).encode()).digest(count*bits//8)
    hist=Counter()
    for i in range(count):
        n=1+int.from_bytes(raw[i*bits//8:(i+1)*bits//8],'big')
        values=[calc(n<<d)+d for d in indices]
        assert values==sorted(values)
        if i<10:
            assert values==[height_direct(n<<d)+d for d in indices]
        hist[tuple(x-values[0] for x in values[1:])]+=1
    equal=[sum(v for k,v in hist.items() if k[j]==0) for j in range(len(indices)-1)]
    partition=Counter()
    for k,v in hist.items():
        partition[''.join(str(int(u==w)) for u,w in zip((0,)+k,k))]+=v
    return dict(bits=bits,count=count,sha256=hashlib.sha256(raw).hexdigest(),
                exponents=indices,equal_to_first=equal,adjacent_equality_masks=dict(sorted(partition.items())))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('remove -O')
    calc=tables()
    out=finite(calc)
    if '--long' in sys.argv:
        out['samples']=[experiment(calc,bits,count) for bits,count in [(64,8192),(256,8192),(1024,4096),(4096,2048)]]
    print(json.dumps(out,indent=1))
