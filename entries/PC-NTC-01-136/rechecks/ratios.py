"""Check the contact weights and grid inequalities with exact arithmetic."""
from endpoints import families,F,prod
from math import factorial

def partitions(r,b):
    if not r:
        yield ()
    for i in range(1,min(r,b)+1):
        for part in partitions(r-i,i):
            yield (i,)+part

def permutations(r):
    total=0
    counts=[0]*(r+1)
    for part in partitions(r,r):
        mult=[part.count(i) for i in range(r+1)]
        weight=factorial(r)//prod(i**mult[i]*factorial(mult[i]) for i in range(1,r+1))
        total+=weight
        for i in range(1,r+1):
            counts[i]+=weight*mult[i]
    assert total==factorial(r)
    assert all(counts[i]*i==total for i in range(1,r+1))

def log_bounds(y):
    # log((1+y)/(1-y)), 0 <= y < 1.
    assert 0<=y<1
    z=y*y
    L=2*sum(y*z**i/(2*i+1) for i in range(6))
    return L,L+2*y*z**6/(13*(1-z))

def check(d):
    n=e=0
    # Compare against the explicit gap after grouping by the cutoffs.
    best={}
    for rows in families(d):
        n+=1
        k=rows[0][0]
        a=F(k,d)
        P=prod(F(b,u) for u,b in rows)
        W=F(d,d-k)
        assert P**k<=W**(d-k)
        m=d//k-1
        merged=[]
        for u,b in rows:
            if merged and merged[-1][1]==u:
                merged[-1]=(merged[-1][0],b)
            else:
                merged.append((u,b))
        equality=(d%k==0 and len(merged)==m and
                  all((m+1)*u==j*d and m*b==j*d for j,(u,b) in enumerate(merged,1)))
        assert (P**k==W**(d-k))==equality
        e+=int(equality)
        key=(k,rows[-1][1])
        best[key]=max(best.get(key,F(1)),P)
    for (k,b),P in best.items():
        a=F(k,d)
        x=log_bounds((P-1)/(P+1))[1]*d/b+a**5/2592
        z=1-a*x
        assert 0<z<1
        assert x<z*log_bounds((1-z)/(1+z))[0]/(1-z)
    return n,e,len(best)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    for r in range(1,29):
        permutations(r)
    print("Cycle weights through order 28")
    totals=[check(d) for d in range(2,19)]
    print("Families, full-interval equalities, endpoint pairs",*map(sum,zip(*totals)))
