"""Exact cross-checks for the signed and smooth models. Python 3.11+."""
from pathlib import Path
from itertools import combinations, permutations
from math import prod
from fractions import Fraction as F
from collections import defaultdict
import json
import re

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")
here = Path(__file__).resolve().parents[1]
app = here / "appendix"
flats = [0,1,1,2,9,80,1305,36519]

def falling(a, k):
    return prod(a-i for i in range(k))

def shapes(n, m):
    for cuts in combinations(range(1,n),m-1):
        ends = (0,)+cuts+(n,)
        yield [b-a for a,b in zip(ends,ends[1:])]

def kernel_count(ds):
    counts = []
    for j in range(sum(ds)):
        t = 1 << j
        total = falling(t-1,ds[0]-1)*prod(falling(t,d) for d in ds[1:])
        def inj(r):
            return prod(t-(1<<i) for i in range(r))
        rem = total - sum(value*inj(i) for i,value in enumerate(counts))
        assert rem >= 0 and rem % inj(j) == 0
        counts.append(rem//inj(j))
    return sum(counts)

labels = json.loads((app/"tables/elem2_all_labels.json").read_bytes())
log = (app/"rowspaces.txt").read_text("utf-8-sig")
totals = [1,3,10,85,1430,45070,2465732]
balanced = [1,3,2,11,17,121,278]
asymmetric = [0,0,0,0,4,12,90]
for n in range(1,8):
    kernels = sum(flats[m]*kernel_count(ds) for m in range(1,n+1) for ds in shapes(n,m))
    assert kernels == labels["rows"][n-1]["physical"]
    rows = re.findall(r"  n=%s tests=(\d+) max=(-?\d+) balanced=(\d+) asymmetric=(\d+)"%n,log)
    assert max(int(r[1]) for r in rows) == 0
    counts = [sum(int(r[i]) for r in rows) for i in (0,2,3)]
    fixed = [flats[n//2],1,0] if n%2==0 else [0,0,0]
    target = [totals[n-1],balanced[n-1],asymmetric[n-1]]
    assert [a+b for a,b in zip(counts,fixed)] == [2*t for t in target]
    print("size",n,"sign orbits",target,"kernel assignments",kernels)

wins = []
for d in range(1,15):
    for mask in range(1<<(d-1)):
        E = (0,)+tuple(i for i in range(1,d) if mask & (1<<(i-1)))+(d,)
        if len({i+j for i in E for j in E}) > len({i-j for i in E for j in E}):
            wins.append(E)
assert len(wins)==4 and all(E[-1]==14 for E in wins)
print("Minimum exponent spans",wins)

def exponent(n):
    out = []
    for p in (2,3):
        e = 0
        while n%p==0:
            n //= p
            e += 1
        out.append(e)
    assert n == 1
    return tuple(out)

def normalize(E):
    images = []
    for (a,b),(r,s),(t,u) in permutations(E,3):
        x,y,v,w = r-a,s-b,t-a,u-b
        det = x*w-y*v
        if abs(det)==1:
            images.append(tuple(sorted((((i-a)*w-(j-b)*v)//det,
                                        ((j-b)*x-(i-a)*y)//det) for i,j in E)))
    return min(images)

def rank(A):
    rows = {}
    pairs = {}
    for i,a in enumerate(A):
        for j in range(i,len(A)):
            k,l = pairs.setdefault(a*A[j],(i,j))
            v = [F(0)]*len(A)
            for col,inc in ((i,1),(j,1),(k,-1),(l,-1)):
                v[col] += inc
            for col,value in enumerate(v):
                if not value:
                    continue
                if col not in rows:
                    rows[col] = [t/value for t in v]
                    break
                v[:] = [u-value*t for u,t in zip(v,rows[col])]
    return len(rows)

smooth = json.loads((app/"smooth288.json").read_bytes())
chu = [
 [12,27,36,96,108,144,162,243,648,864,1944],
 [8,18,32,36,48,216,324,432,486,864,1944],
 [4,9,12,32,36,48,54,81,216,288,648],
 [1,6,8,9,24,72,108,288,324,432,2592],
 [3,18,24,27,72,108,324,864,972,1296,7776]]
models = smooth+chu
groups = defaultdict(list)
for i,A in enumerate(models,1):
    assert rank(A)==len(A)-3
    groups[normalize(list(map(exponent,A)))].append(i)
assert list(groups.values()) == [[1,3],[2],[4,6],[5],[7,8,9,10,11]]
print("Unimodular classes",list(groups.values()))
for ids,(x,y,s,d) in zip(groups.values(),[(2,3,79,125),(2,3,91,147),
                         (F(1,2),F(1,3),81,129),(2,F(8,3),90,147),(F(1,4),F(2,5),64,99)]):
    A = models[ids[0]-1]
    B = {x**i*y**j for i,j in map(exponent,A)}
    assert len(B)==len(A)
    assert (len({a+b for a in B for b in B}),len({a-b for a in B for b in B}))==(s,d)
    print("model",ids[0],"rank of relation matrix",len(A)-3,"surplus",s-d)
