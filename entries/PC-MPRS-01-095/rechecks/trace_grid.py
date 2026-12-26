"""Joint trace and column counts by divisors and by residue grids."""
from collections import Counter
from math import gcd

def direct(X):
    a0=Counter()
    for n in range(3,X+1):
        for a in range(2,n):
            d=n-a
            for c in range(1,a):
                if (a*d-1)%c==0:
                    assert (a*d-1)//c>0
                    a0[a,d,(a-1)//c]+=1
    return a0

def grid(X):
    out=Counter()
    for c in range(1,X):
        for j in range(1,c+1):
            if gcd(j,c)>1:
                continue
            h=pow(j,-1,c) or 1
            for a in range(j+c,X,c):
                for d in range(h,X-a+1,c):
                    out[a,d,(a-1)//c]+=1
    return out

def tail(X,M,A,D):
    # Count d in its inverse class up to the smaller upper bound.
    result=0
    for c in range(1,(min(A,X-1)-1)//M+1):
        for j in range(1,c+1):
            if gcd(j,c)>1:
                continue
            h=pow(j,-1,c) or 1
            for a in range(M*c+j,min(A,X-1)+1,c):
                result+=(min(D,X-a)+c-h)//c
    return result

for X in [3,4,5,16,41,103,180]:
    raw=direct(X)
    assert raw==grid(X)
    for M in [1,2,3,4,8,13,X//2,X-1,X]:
        for A,D in [(X,X),(X//2,X//2),(X//4,4*X//5),(X,1)]:
            exact=sum(v for (a,d,m),v in raw.items() if m>=M and a<=A and d<=D)
            assert exact==tail(X,M,A,D)
    print("Trace bound",X,"positive-column count",sum(raw.values()))
# Additional exact tail counts at increasing trace bounds.
for X in [200,500,1000]:
    values=[tail(X,m,X,X) for m in (1,2,5,10,20,50)]
    assert all(values[j]>values[j+1] for j in range(5))
    print("Tail counts",X,values)
