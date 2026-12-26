"""Round-trip tests for both parity-separated injections and two label counts."""
from collections import Counter
from functools import lru_cache
from math import isqrt

def parts(t, high):
    if t == 0:
        yield ()
    for j in range(min(t,high),0,-1):
        for rest in parts(t-j,j):
            yield (j,)+rest

def sorted_parts(seq):
    return tuple(sorted((v for v in seq if v),reverse=True))

def triangle(j):
    return j*(j+1)//2

def member(seq,low,hi):
    a = [s for s in seq if s % 2 == int(low[0]=='o')]
    b = [s for s in seq if s not in a]
    return (not a or not b or max(a)<min(b)) and (low[1]=='u' or len(set(a))==len(a)) and (hi[1]=='u' or len(set(b))==len(b))

def encode(sigma):
    pairs, pos, holes = [], [], []
    for v,f in Counter(sigma).items():
        assert v%2
        pairs.extend([v]*(f//2))
        if f%2:
            if v%4 == 1:
                pos.append(v//4)
            else:
                holes.append(-v//4)
    c = len(pos)-len(holes)
    depth = min(holes+[0])-abs(c)-2
    sites = sorted(pos+[j for j in range(depth,0) if j not in holes],reverse=True)
    r = 2*c-1 if c>0 else -2*c
    delta = sorted_parts(pairs+[2*(v+i-c) for i,v in enumerate(sites,1)])
    assert sum(sigma)==triangle(r)+2*sum(delta)
    assert len(sigma)>=(r+1)//2+2*delta.count(1)
    return r,delta

def decode(r,delta):
    c = (r+1)//2 if r%2 else -r//2
    rho = [v//2 for v in delta if v%2==0]
    depth = len(rho)+abs(c)+2
    sites = {(rho[i] if i<len(rho) else 0)+c-i-1 for i in range(depth)}
    a = [4*v+1 for v in sites if v>=0]
    b = [-4*v-1 for v in range(c-depth,0) if v not in sites]
    sigma = sorted_parts(a+b+2*[v for v in delta if v%2])
    assert encode(sigma)==(r,delta)
    return sigma

def prepend(d,k,stair):
    z = d + (0,)*max(0,k-len(d))
    return tuple(2*v+(2*(k-i)-1 if stair else 1) if i<k else 2*v for i,v in enumerate(z))

def four(src):
    k = sum(v%2 for v in src)
    d = sorted_parts((v-(2*(k-i)-1 if i<k else 0))//2 for i,v in enumerate(src))
    r = k+(0,0,1,-1)[k%4]
    b = (k*k-triangle(r))//2
    if b >= 0:
        return decode(r,d+(1,)*b)
    if 1 in d:
        return decode(r,d[:-1])
    assert k==2
    for h in (3,4,5):
        if h in d:
            z = list(d)
            z.remove(h)
            return decode(4,tuple(z)+(1,)*(h-3))
    if not d:
        return (4,)
    large = [2*v-3 for v in d if v>=6]
    M = 3*len(large)+4*d.count(2)+2
    f = (2*M)%3
    assert 5*f<=M
    return sorted_parts(large+[5]*f+[3]*((M-5*f)//3)+[2])

def invfour(target):
    if target==(4,):
        return prepend((),2,True)
    if 2 in target:
        large = [(v+3)//2 for v in target if v>=9]
        a = (sum(target)-4-2*sum(large))//4
        return prepend(tuple(large+[2]*a),2,True)
    r,d = encode(target)
    if r==4 and d.count(1)<3:
        return prepend(sorted_parts([v for v in d if v>1]+[3+d.count(1)]),2,True)
    k = r+(0,0,1,-1)[r%4]
    b = (k*k-triangle(r))//2
    d = d[:len(d)-b] if b>=0 else d+(1,)
    return prepend(d,k,True)

@lru_cache(maxsize=None)
def labels(t):
    return [(r,k) for r in range(isqrt(2*t)+1) for k in range(isqrt(t)+1)
            if (t-triangle(r)-k*k)%2==0 and t-triangle(r)-k*k>=max(0,k-(r+1)//2)]

def six(src):
    a = sum(v%2 for v in src)
    mu = sorted_parts(v//2 for v in src if v>=4)
    t = sum(src)-2*sum(mu)
    r,k = labels(t)[a//2]
    sigma = decode(r,mu+(1,)*((t-triangle(r)-k*k)//2))
    assert len(sigma)>=k
    return tuple(v+(2*(k-i)-1 if i<k else 0) for i,v in enumerate(sigma))

def invsix(target):
    k = sum(1 for v in target if v%2==0)
    r,d = encode(tuple(v-(2*(k-i)-1 if i<k else 0) for i,v in enumerate(target)))
    mu = tuple(v for v in d if v>1)
    t = sum(target)-2*sum(mu)
    a = 2*labels(t).index((r,k))+t%2
    return prepend(mu+(1,)*((t-a)//2),a,False)

def bound(T):
    counts = [0]*(T+1)
    for r in range(isqrt(2*T)+1):
        for k in range(isqrt(T)+1):
            d = max(0,k-(r+1)//2)
            b = triangle(r)+k*k+2*((d+1)//2)
            if b<=T:
                counts[b]+=1
    for i in range(2,T+1):
        counts[i]+=counts[i-2]
    assert all(a>=t//2+1 for t,a in enumerate(counts))
    assert [t for t,a in enumerate(counts) if a==t//2+1]==[0,1,2,4,5,8]
    for t in range(T+1):
        direct = 0
        for r in range((isqrt(8*t+1)-1)//2+1):
            w = t-triangle(r)
            K = min(isqrt(w),(isqrt(1+4*(w+(r+1)//2))-1)//2)
            direct += (K+2-w%2)//2
        assert direct==counts[t]
    for t in (9,10):
        steps=0
        while t<1764:
            steps+=1
            h = counts[t]
            e = 2*h-4+t%2
            assert e>=t
            last = t,h,e
            t = e+2
        print("parity checkpoints",steps,last)
    print("last label count",T,counts[-1])

def trial(T):
    counts = [0,0]
    classes = [(('eu','od'),('ed','ou'),four,invfour),
               (('eu','ou'),('ou','ed'),six,invsix)]
    for n in range(T+1):
        pp = list(parts(n,n))
        for i,(src,dest,encode_map,undo) in enumerate(classes):
            sources = [s for s in pp if member(s,*src)]
            targets = {s for s in pp if member(s,*dest)}
            images=set()
            for s in sources:
                u = encode_map(s)
                assert u not in images and u in targets and undo(u)==s,(s,u)
                images.add(u)
            assert (images == targets)==(n in ((0,1,4),(0,1,2,4))[i])
            counts[i]+=len(images)
    print("round trips through",T,counts)

if __name__=="__main__":
    bound(4095)
    trial(34)
