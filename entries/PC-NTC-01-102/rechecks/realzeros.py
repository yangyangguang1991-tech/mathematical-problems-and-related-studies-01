"""Integer-arithmetic checks of the examples and identities."""
from collections import defaultdict
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

def multiply(x,y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]

def moments(terms, limit=3):
    output = []
    for j in range(limit+1):
        terms = list(terms)
        output.append((sum(c[0] for c,lam in terms),sum(c[1] for c,lam in terms)))
        terms = [(multiply(c,lam),lam) for c,lam in terms]
    return output

triple = [((1,0),(-8,-8)),((4,0),(-2,4)),((4,0),(4,-2)),((-9,0),(0,0))]
assert moments(triple) == [(0,0)]*3+[(1440,-1440)]
print("Triple zero",moments(triple))
for m in range(-20,21):
    p = [((-1,1),(0,0)),((2,0),(1,m)),((-1,-1),(2,0))]
    q = [((1,0),(2,2*m)),((1,0),(-2,2*m)),((-2,0),(1,m)),
         ((-2,0),(-1,m)),((2,0),(0,0))]
    assert moments(p)[0:2] == [(0,0),(0,2*(m-1))]
    if m==1:
        assert moments(p)[2]==(-4,0)
    assert moments(q) == [(0,0),(0,0),(4*(1-m*m),0),(0,12*m*(3-m*m))]
print("Parity examples checked at 41 frequencies")

# The real equations at even and odd times. Pairs (i,j) represent b^i u^j.
S,T,R = [0,2,4],[2,4,6],6
even = {(0,3):1,(R,0):-1}
for h in S:
    even[h,2]=-1
for h in T:
    even[h,1]=1
expanded={(0,0):1}
for h in S:
    nxt=defaultdict(int)
    for (i,j),v in expanded.items():
        nxt[i+h,j]-=v
        nxt[i,j+1]+=v
    expanded=dict(nxt)
assert expanded == even
odd = {k:-v for k,v in even.items()}
odd[0,3]=1
at_b = [0]*8
for (i,j),v in odd.items():
    at_b[i+j]+=v
for i in range(7,2,-1):
    for j in (1,2,3):
        at_b[i-j]+=at_b[i]
    at_b[i]=0
assert at_b==[0]*8
print("Even cubic factorization and odd cubic reduction verified")

factors = [{(1,0):1,(0,1):1,(0,0):-2},
           {(1,1):1,(1,0):1,(0,1):1,(0,0):2}]
p = defaultdict(int)
for ((i,j),a),((k,l),b) in product(*(f.items() for f in factors)):
    p[i+k,j+l]+=a*b
assert {k:v for k,v in p.items() if v} == {(2,0):1,(0,2):1,(2,1):1,(1,2):1,(0,0):-4}
print("Five-term factorization verified")
