"""Finite binary-mode lower certificate for Jane's rosary.
Python 3.11+, NumPy. Run with python stopping.py [h [numerator [denominator]]].
Each computation is exact by the signed 64-bit bound below.
"""
import sys
import numpy as np

def arrays(h):
    ns = [np.array([0], dtype=np.int8)]
    p = np.array([-1], dtype=np.int8)
    for t in range(1, h + 1):
        q = 1 << (t - 1)
        mask = q - 1
        n = np.empty(2 * q, dtype=np.int8)
        pnext = np.full(2 * q, -1, dtype=np.int8)
        chunk = 1 << 17
        for i in range(0, q, chunk):
            j = min(q, i + chunk)
            u = np.arange(i, j, dtype=np.int64)
            v = 3 * u
            v0 = v & mask
            v1 = (v + 1) & mask
            v2 = (v + 2) & mask
            n[2*i:2*j:2] = np.maximum(ns[-1][v0],p[v1])
            n[2*i+1:2*j:2] = np.maximum(ns[-1][v2],p[v2])
            pnext[2*i:2*j:2] = p[v0]
            if t >= 2:
                idx = ((v[1::2] - 1) >> 1) & ((q >> 1) - 1)
                target = pnext[2*i+2:2*j:4]
                np.maximum(target, ns[-2][idx]+1, out=target)
        p = pnext
        ns.append(n)
    return ns, p

def solver(h, r, s, cap=22):
    """Generate only the requested blocks above cap. No temporary data files."""
    base=min(h,cap)
    ns,p=arrays(base)
    counts=np.zeros(h+1,dtype=np.int64)
    def ordinary(t,z):
        if t<=base:
            return ns[t][z]
        v=3*(z>>1)
        odd=z&1
        mask=(1<<(t-1))-1
        answer=ordinary(t-1,(v+2*odd)&mask)
        w=(v+1+odd)&mask
        # Compare with the second state P at level t-1. At odd
        # indices P is -1. At 2u one branch vanishes by parity.
        level=t-1
        if level==base:
            return np.maximum(answer,p[w],out=answer)
        where=np.flatnonzero((w&1)==0)
        w=w[where]
        while level>base and where.size:
            u=w>>1
            take=(u&1)!=0
            if take.any():
                j=where[take]
                child=((3*u[take]-1)>>1)&((1<<(level-2))-1)
                answer[j]=np.maximum(answer[j],ordinary(level-2,child)+1)
            level-=1
            where=where[~take]
            w=(3*u[~take])&((1<<level)-1)
        if where.size:
            answer[where]=np.maximum(answer[where],p[w])
        return answer
    def get(t,i,j):
        if t<=base:
            a=ns[t][i:j]
        else:
            a=ordinary(t,np.arange(i,j,dtype=np.int32))
        if t==h:
            counts[:]+=np.bincount(a,minlength=len(counts))
        return a
    assert 0 <= r <= s and s > 0 and h * s * 2**h < 2**63
    # Partition by a fixed number of low bits. At level t, the two
    # continuations are separated by 2**t. Only one block per level is live.
    low = min(16, base, h-1)
    block = 1 << low
    def subtree(t, i):
        q = 1 << t
        j = i + block
        if t == h-1:
            v = get(h,i,j).astype(np.int64) + get(h,i+q,j+q)
            a = s*v - 2*r*h
        else:
            a = subtree(t+1,i)
            a += subtree(t+1,i+q)
        stop = (s*get(t,i,j).astype(np.int64) - r*t) << (h-t)
        return np.maximum(a, stop, out=a)
    a = subtree(low,0)
    for t in range(low-1,0,-1):
        q = 1 << t
        a[:q] += a[q:2*q]
        stop = (s*ns[t].astype(np.int64) - r*t) << (h-t)
        np.maximum(a[:q],stop,out=a[:q])
    return int(a[0]) + int(a[1]), np.trim_zeros(counts,"b").tolist()

def demo(h,r,s):
    assert 2 <= h <= 30
    x,counts=solver(h,r,s)
    print('h',h,'histogram',counts,flush=True)
    print('r',r,'s',s,'score',x,flush=True)
    return x

if __name__ == '__main__':
    h = int(sys.argv[1]) if len(sys.argv)>1 else 23
    r = int(sys.argv[2]) if len(sys.argv)>2 else 2269818
    s = int(sys.argv[3]) if len(sys.argv)>3 else 10**7
    score = demo(h,r,s)
    assert score > 0
