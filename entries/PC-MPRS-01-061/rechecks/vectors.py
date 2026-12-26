"""Check the vector weights and covariance using exact residues."""
from collections import Counter
W=[]
for r in range(10):
    row=tuple(9*sum(d<=r for d in D)-r*len(D)
              for D in ((1,3,7,9),(5,),(2,4,6,8)))
    assert sum(row)==0
    W.append(row)
assert all(tuple(-x for x in W[9-i])==W[i] for i in range(10))
G=[[sum(w[i]*w[j] for w in W) for j in range(3)] for i in range(3)]
assert G==[[132,-66,-66],[-66,60,6],[-66,6,60]]
assert G[1][1]*G[2][2]!=G[1][2]**2
C=Counter()
correction={}
for n in range(30000):
    if n:
        u=n
        while u%10==0:
            u//=10
        C[pow(u,n,10)]+=1
    weights=tuple(sum(W[int(d)][i] for d in str(n)) for i in range(3))
    v=tuple(900*C[t]-n*f-100*y for t,f,y in zip((1,5,6),(112,100,310),weights))
    assert correction.setdefault(n%100,v)==v
print("ten column vectors",W)
print("810 times the covariance",G)
print("periodic remainder checked on",n+1,"prefixes")