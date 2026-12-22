"""Exact tests for finite intersections of real linear orbits with a hyperplane."""
from fractions import Fraction
from itertools import combinations
from math import comb

def mv(a,v):
    return [sum(c*x for c,x in zip(row,v)) for row in a]

def det(a):
    if not a:
        return 1
    return sum((-1)**j * x * det([r[:j]+r[j+1:] for r in a[1:]])
               for j,x in enumerate(a[0]))

def check(times):
    g=len(times)+1
    lam=list(range(2,2+g))
    rows=[[x**n for x in lam] for n in times]
    c=[(-1)**j * det([r[:j]+r[j+1:] for r in rows]) for j in range(g)]
    assert all(c)
    assert mv(rows,c)==[0]*(g-1)
    s=[[int(i==j) for j in range(g)] for i in range(g)]
    s[0]=[x+y for x,y in zip(c,s[1])]
    # On writing y = S x, the last g-1 coordinates are unchanged.
    a=[[Fraction(lam[0])]+[Fraction(s[0][j]*(lam[j]-lam[0])) for j in range(1,g)]]
    a.extend([[int(i==j)*lam[i] for j in range(g)] for i in range(1,g)])
    v=mv(s,[1]*g)
    hits=[]
    for n in range(21):
        assert v==mv(s,[x**n for x in lam])
        if v[0]==v[1]:
            hits.append(n)
        v=mv(a,v)
    assert hits==list(times)
    return 1

def main():
    a=[[1,1,0],[0,1,1],[0,0,1]]
    q=[1,0,1]
    hits=[]
    for n in range(51):
        assert q==[1+comb(n,2),n,1]
        if q[0]==q[1]:
            hits.append(n)
        q=mv(a,q)
    assert hits==[1,2]
    print('Unipotent example, hits',hits)
    count=sum(check(t) for r in range(1,6) for t in combinations(range(8),r))
    print(count,'positive-spectrum examples, times 0 through 20')
    for d in range(1,101):
        assert 3*(2*comb(d+3,d)-3)==d**3+6*d**2+11*d-3
    print('Three-dimensional bound checked for degrees 1 through 100')

if __name__=='__main__':
    main()
