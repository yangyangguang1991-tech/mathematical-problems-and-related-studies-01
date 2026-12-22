"""Small exact cross-check for the extremum with given minimum cut.
No third-party modules. The proof for arbitrary orders is in the main paper.
Vertex labels and integer multiplicities are retained in the enumeration.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial
import json

def parts(n):
    def visit(lab,k):
        if len(lab)==n:
            yield tuple(lab),k
        else:
            for j in range(k+1):
                yield from visit(lab+[j],max(k,j+1))
    yield from visit([0],1)

@lru_cache(None)
def bn(n,lam,s):
    p=s**lam
    return sum(comb(n,j)*p**j*(1-p)**(n-j)*sum(factorial(k-1)
        for _,k in parts(j) if k>=2) for j in range(2,n+1))

def run():
    report={}
    for n,top in [(3,4),(4,3),(5,1)]:
        ed=list(combinations(range(n),2))
        forms=[(k,factorial(k-1),tuple(i for i,(u,v) in enumerate(ed) if a[u]!=a[v]))
                for a,k in parts(n) if k>=2]
        # Use a square radius so odd lambda also gives rational p.
        sr=[Q(1,2),Q(2,3)]
        pw={s:[(s*s)**i for i in range(top*len(ed)+1)] for s in sr}
        ct=Counter()
        for w in product(range(top+1),repeat=len(ed)):
            terms=[(k,c,sum(w[i] for i in ids)) for k,c,ids in forms]
            lam=min(z for k,c,z in terms if k==2)
            if lam==0: continue
            ct['connected']+=1
            thick=(lam%2==0 and all(m==lam//2 for m in w if m)
                   and all(sum(1 for e,m in zip(ed,w) if v in e and m)>0 and
                           sum(1 for e,m in zip(ed,w) if v in e and m)==2 for v in range(n)))
            for s in sr:
                ag=sum(c*pw[s][z] for k,c,z in terms)
                b=bn(n,lam,s)
                if (ag>b or ((ag==b)!=thick)): raise ArithmeticError((n,w,s,ag,b))
                ct['exact_comparisons']+=1
                ct['equalities']+=ag==b
        report[n]=dict(ct)
    print(json.dumps(report,indent=2))
if __name__=='__main__':run()