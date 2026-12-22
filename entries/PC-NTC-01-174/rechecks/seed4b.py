"""All-phase quaternary seed theorem. A byte records reachability of a point."""
from math import gcd
from collections import Counter
from functools import lru_cache
if not __debug__:
    raise SystemExit("Use ordinary Python without -O.")

def layer(p,w,K):
    width = 1 if K==3 else ((K-4)*w-1)//4
    needed = (K*max(p,w-p)+w)//3
    done = bytes([1])*needed
    start = bytes([1])*width
    if done in start:
        return 0
    # The depth bound suffices for termination. Eviction changes only runtime.
    @lru_cache(maxsize=32768)
    def visit(s,left):
        if done in s:
            return 0
        if left==0:
            raise AssertionError((p,w,K,len(s)))
        src=bytearray(3*len(s))
        src[::3]=s
        v=int.from_bytes(src,'little')
        y=v | (v<<(8*K*p)) | (v<<(8*K*w))
        z=y | (y<<(8*(w-p))) | (y<<(8*w))
        image=z.to_bytes((z.bit_length()+7)//8,'little')
        d=0
        for a in range(4):
            r=image[a::4].strip(b'\0')
            assert r
            if done not in r:
                d=max(d,visit(r,left-1))
        return 1+d
    depth=visit(start,20)
    visit.cache_clear()
    return depth

def test(limit):
    hist=Counter()
    cases=0
    deepest = [0,0,0]
    for w in range(2,limit+1):
        for p in range(1,w//2+1):
            if gcd(p,w)!=1 or len({0,p%3,w%3})!=3 or len({0,p%4,w%4})!=3:
                continue
            cases += 1
            counts=[]
            for i,K in enumerate((3,9,27)):
                d=layer(p,w,K)
                deepest[i]=max(deepest[i],d)
                counts.append(d)
            hist[counts[0]]+=1
            if w<=20:
                print(p,w,*counts)
        if w%20==0:
            print('Width, cases, maximum depths', w,cases,deepest,flush=True)
    print("Level one histogram",sorted(hist.items()))
test(80)
