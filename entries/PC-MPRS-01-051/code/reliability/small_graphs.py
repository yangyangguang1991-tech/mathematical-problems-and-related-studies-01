"""Check cut estimates and all small matching deletions by exact counts."""
from fractions import Fraction as F
from itertools import combinations
from math import comb

def coefficients(n, m):
    edges = list(combinations(range(n), 2))
    for i in range(m):
        edges.remove((2*i,2*i+1))
    a = [0]*(len(edges)+1)
    for mask in range(1<<len(edges)):
        parts = [1<<j for j in range(n)]
        for j,(x,y) in enumerate(edges):
            if mask >> j & 1:
                xy = parts[x] | parts[y]
                parts = [z if not z & xy else xy for z in parts]
        if len(set(parts)) > 1:
            continue
        k = mask.bit_count()
        for j in range(k+1):
            a[len(edges)-k+j] += (-1)**j*comb(k,j)
    return a

def by_cut(n, m):
    if n == 1:
        return [1]
    a = [1]+[0]*(comb(n,2)-m)
    for mask in range(1, (1<<n)-1, 2):
        k = mask.bit_count()
        s = [(mask >> (2*i)) & 3 for i in range(m)]
        cut = k*(n-k) - s.count(1) - s.count(2)
        for j,x in enumerate(by_cut(k,s.count(3))):
            a[cut+j] -= x
    return a

for n in range(1,7):
    for m in range(n//2+1):
        a = coefficients(n,m)
        assert a == by_cut(n,m)
        if (n,m) == (2,1):
            assert a == [0]
            continue
        r = -F(1,3 if m else 2)
        value = sum(x*r**i for i,x in enumerate(a))
        assert value >= 0 and (value == 0) == ((n,m) in ((3,0),(4,2)))
        print(n, m, "common negative endpoint", value)
