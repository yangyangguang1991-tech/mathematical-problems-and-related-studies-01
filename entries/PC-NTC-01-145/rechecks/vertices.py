"""Exact vertex comparisons for three available right endpoints."""
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

right = (F(1,4), F(7,20), F(13,20))
A = (F(2,9), F(1,3), F(5,9))
B = (right[0], F(1,3), F(1,2))


def dot(c,x):
    return sum(i*j for i,j in zip(c,x))


def solve(eqs):
    a = [list(map(F,c)) + [F(y)] for c,y in eqs]
    n = len(a)
    for j in range(n):
        k = next((k for k in range(j,n) if a[k][j]), None)
        if k is None:
            return None
        a[j],a[k] = a[k],a[j]
        a[j] = [v/a[j][j] for v in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i],a[j])]
    return tuple(row[-1] for row in a)


def points(indices):
    b = tuple(right[i] for i in indices)
    n = len(b)
    constraints = []
    for i in range(n):
        e = tuple(int(k==i) for k in range(n))
        constraints.extend(((e,b[i-1] if i else F(0)),(tuple(-x for x in e),-b[i])))
    for h in product(*(range(1//v+2) for v in b)):
        top = dot(h,b)
        if top>1 and all(top-v<=1 for k,v in zip(h,b) if k):
            constraints.append((h,1))
    for eqs in combinations(constraints,n):
        u = solve(eqs)
        if u is None or any(dot(c,u)<r for c,r in constraints):
            continue
        full = list(right)
        for i,value in zip(indices,u):
            full[i] = value
        yield tuple(full)


def values(u):
    r = [b/a for a,b in zip(u,right)]
    return prod(r),sum(r)-3


def main():
    vs = set()
    for size in (1,2,3):
        for indices in combinations(range(3),size):
            vs.update(points(indices))
    result = {v:values(v) for v in vs}
    for col,winner in enumerate((A,B)):
        maximum = max(r[col] for r in result.values())
        assert [u for u,r in result.items() if r[col]==maximum] == [winner]
    assert result[A]==(F(22113,16000),F(69,200))
    assert result[B]==(F(273,200),F(7,20))
    assert result[A][0]/result[B][0]==F(81,80)
    assert result[B][1]-result[A][1]==F(1,200)
    # Both sides after clearing denominators are polynomials of degree at most two.
    for x in (F(2,9),F(1,4),F(23,100)):
        q = values((x,F(1,3),1-2*x))[1]
        assert (q-result[A][1])*200*x*(1-2*x) == (9*x-2)*(102*x-25)
    print("Distinct vertex images in three coordinates:",len(vs))
    for name,u in (("A",A),("B",B)):
        print(name, "exp(M) and Q:", *result[u])
    print("Threshold coefficient and log argument:", 200, F(81,80))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    main()
