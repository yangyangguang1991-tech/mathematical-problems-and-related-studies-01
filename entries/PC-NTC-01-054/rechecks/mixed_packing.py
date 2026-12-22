"""Construct and check periodic mixed packings with no external data.
All calculations use integers. A failed search is never a certificate."""
from collections import Counter
from itertools import combinations_with_replacement
from math import gcd
from pathlib import Path
import sys

P, Q = 6, 19
K = 5

def shapes():
    for j in range(1,K+1):
        M = 3*j+1
        for u in range(1,(M+1)//2):
            v = M-2*u
            if gcd(u,v)==1:
                yield j,u,u+v
                yield j,v,u+v

def scales(j,l,c,d):
    # j is the host. The guest is {0,c,d} after a modular automorphism.
    e = Q*l-(3*l+1)*(P*(3*j+1)-Q*j)
    assert e>0
    for g in range(1, d*l*Q//e+1):
        u = max(0,((g-d)*l+3*l)//(3*l+1))
        if c%g and d%g and (d-c)%g:
            u = max(u,(g+6)//7)
        if (j*g+u)*Q < P*g*(3*j+1):
            yield g

def cases():
    S = list(shapes())
    for (l,c,d),(j,a,b) in combinations_with_replacement(S,2):
        if j==1:
            continue
        for g in scales(j,l,c,d):
            for h in scales(l,j,a,b):
                if gcd(g,h)>1 or {a*g,b*g,(b-a)*g} & {c*h,d*h,(d-c)*h}:
                    continue
                yield a*g,b*g,c*h,d*h

def place(t,n):
    shapes = [(0,t[0],t[1]),(0,t[2],t[3])]
    if any(len({x%n for x in s})!=3 for s in shapes):
        return
    need = (n*P+Q-1)//Q
    if need*3 > n:
        return
    masks = {}
    for typ,offsets in enumerate(shapes):
        for pos in range(n):
            mask = sum(1<<((pos+e)%n) for e in offsets)
            masks.setdefault(mask,(typ,pos))
    choices = [[x for x in masks if (x>>i)&1] for i in range(n)]
    def visit(free,extra,remaining):
        if remaining==0:
            return True
        if len(dead)>4000 or (free,remaining) in dead:
            return False
        cells = free
        allowed = [0]*7
        while cells:
            cell = cells & -cells
            cells -= cell
            opts = [x for x in choices[cell.bit_length()-1] if x&free==x]
            if len(opts)<len(allowed):
                best,allowed = cell,opts
                if len(allowed)<2:
                    break
        for x in allowed:
            answer.append(masks[x])
            if visit(free^x,extra,remaining-1):
                return True
            answer.pop()
        if extra and visit(free^best,extra-1,remaining):
            return True
        dead.add((free,remaining))
        return False
    dead = set()
    for typ,s in enumerate(shapes):
        answer = [(typ,0)]
        if visit((1<<n)-1-sum(1<<(e%n) for e in s),n-3*need,need-1):
            return answer

def verify(t,n,w):
    assert Q*len(w)>=P*n
    points = []
    for typ,pos in w:
        assert typ in (0,1) and 0<=pos<n
        points += [(x+pos)%n for x in (0,t[2*typ],t[2*typ+1])]
    assert len(set(points))==3*len(w)

# In each excluded pair at least one of the two ratio equations must fail.
EXCLUDED = {(3,5,4,12),(2,5,8,12),(1,7,4,9),(6,7,5,9)}

def generate():
    cache = {}
    for t in cases():
        if t in EXCLUDED:
            continue
        for n in range(3,58):
            if n<3*((n*P+Q-1)//Q):
                continue
            key = (n,tuple(x%n for x in t))
            if key not in cache:
                cache[key] = place(t,n)
            w = cache[key]
            if w:
                verify(t,n,w)
                print(*t,n,*(pos+n*typ for typ,pos in w))
                break
        else:
            raise AssertionError(t)

def check():
    # Each line has the four scaled offsets, period n, then starts.
    # The first shape uses codes 0..n-1, the second n..2n-1.
    rows = {}
    for line in Path(__file__).with_name("placements.dat").read_text(encoding="ascii").splitlines():
        a,b,c,d,n,*codes = map(int,line.split())
        t = a,b,c,d
        assert t not in rows and 3<=n<=57
        verify(t,n,[divmod(code,n) for code in codes])
        rows[t] = n
    expected = list(cases())
    assert len(set(expected))==len(expected)
    assert set(rows).isdisjoint(EXCLUDED) and set(rows)|EXCLUDED==set(expected)
    print("threshold",P,Q,"templates",len(list(shapes())),"pairs",len(expected))
    print("periods",sorted(Counter(rows.values()).items()))
    print("verified packings",len(rows))
    print("algebraic exclusions in the paper",sorted(EXCLUDED))

if __name__=="__main__":
    if sys.argv[1:]==["--generate"]:
        generate()
    elif sys.argv[1:]:
        raise SystemExit("usage: mixed_packing.py [--generate]")
    else:
        check()
