"""Exact checks of finite arithmetic used in Theorems A, B and C."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd,prod

def reducepoly(P,Q):
    C=defaultdict(int)
    for (a,b),x in P.items():
        for (i,j),y in Q.items():
            C[a+i,b+j]+=x*y
    return {k:v for k,v in C.items() if v}

assert reducepoly({(1,1):1,(-1,1):2,(0,0):-2},
                  {(0,2):2,(1,1):1,(-1,1):2,(0,0):2})=={
    (2,2):1,(-2,2):4,(1,3):2,(-1,3):4,(0,0):-4}
for d in range(2,101):
    z={(2*j,j):4**(d-j) for j in range(d)}
    p=reducepoly(z,{(0,0):1,(2,1):F(-1,4),(-2,1):-4,
                    (0,2):1,(1,1):F(1,2)})
    assert len(p)==d+4 and len({i for i,j in p})==d+4
    assert all(v.denominator==1 for v in p.values())
print("Factor expansions checked, orders 5 through 104")
caps=[]
for terms in (3,4):
    N=terms*2
    for blocks in range(2,N//2+1):
        for d in range(1,N-blocks+1):
            cap=8-2*blocks+d-1
            caps.append(d*(cap+1))
assert max(caps)==60
print("Largest tuple length from the centered count",max(caps))
# No proper step divisor of M can give a complete fiber of solutions.
primes=(3,5,7,11,13,17,19)
cases=0
for k in range(1,6):
    for ps in combinations(primes,k):
        M=prod(ps)
        if M>100000:
            continue
        S={x for x in range(M) if (x*x-1)%M==0}
        assert len(S)==2**k
        for step in (M//p for p in ps):
            assert all(any((x+step*j)%M not in S for j in range(M//gcd(M,step))) for x in S)
        cases+=1
print("Squarefree branch counts and forbidden smaller moduli",cases)
