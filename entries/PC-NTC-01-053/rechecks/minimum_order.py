"""Exact rational moment interpolation for the minimum-order example."""
from math import comb, lcm
from fractions import Fraction as Q

def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a

def coprime(a, b):
    a,b = trim(list(map(Q,a))),trim(list(map(Q,b)))
    while b:
        while len(a) >= len(b):
            z = a[-1]/b[-1]
            for j in range(1,len(b)+1):
                a[-j] -= z*b[-j]
            trim(a)
        a,b = b,a
    return len(a) == 1

def solve(mat):
    n = len(mat)
    for q in range(n):
        i = next(r for r in range(q,n) if mat[r][q])
        mat[q],mat[i] = mat[i],mat[q]
        pivot = mat[q][q]
        mat[q] = [v/pivot for v in mat[q]]
        for r in range(n):
            if r != q and mat[r][q]:
                mat[r] = [x-mat[r][q]*y for x,y in zip(mat[r],mat[q])]
    return [row[-1] for row in mat]

def moments(p, r):
    return [comb(r,i)*sum(c*a**(r-i)*b**i for (a,b),c in p.items())
            for i in range(r+1)]

def model(target):
    k = 1+max(target)
    nodes = [(k*b+j,b) for b in range(k) for j in range(k-b)]
    extra = (k*k,k)
    mat = []
    for r in range(k):
        for i in range(r+1):
            row = [Q(comb(r,i)*a**(r-i)*b**i) for a,b in nodes+[extra]]
            row[-1] = Q(target.get(r,{}).get(i,0))-row[-1]
            mat.append(row)
    p = dict(zip(nodes, solve(mat)))
    p[extra] = Q(1)
    for r in range(k):
        assert moments(p,r) == [target.get(r,{}).get(i,0) for i in range(r+1)]
    # A common denominator does not affect zeros.
    M = lcm(*(c.denominator for c in p.values()))
    p = {key:int(M*c) for key,c in p.items() if c}
    q = [sum(2**a*c for (a,b),c in p.items() if b==j) for j in range(k+1)]
    for step in range(1,2*k+2):
        s = q[:]
        s[0] += step*2**(k*k+1)
        if coprime(s,s[::-1]):
            break
    else:
        raise AssertionError("no admissible perturbation")
    for j in range(k+1):
        p[(k*k+1+j,0)] = step*(-1)**(k-j)*comb(k,j)
    assert len(p) == len(set(a for a,b in p))
    for r in range(k):
        assert moments(p,r) == [M*target.get(r,{}).get(i,0) for i in range(r+1)]
    print("baseline",min(target),"highest prescribed order",k-1,
          "terms",len(p),"scale",M,"step",step)
    for r in target:
        print("T",r,moments(p,r))
    print("terms (a,b,c)",sorted((a,b,c) for (a,b),c in p.items()))

if __name__ == "__main__":
    model({4:{0:6,2:5,4:1},5:{0:2,2:1},6:{0:1}})
    model({2:{0:2,2:1},3:{},4:{},5:{},6:{},7:{0:1}})
