"""Independent dynamic program for (2) and divisor sieve for the six windows."""
from math import comb, prod

def bound(h,k):
    # After c classes store the minimum forced z for every partial row sum.
    table={(0,0):0}
    ways={(0,0):1}
    for c in range(5):
        nxt={}
        counts={}
        for (i,j),cost in table.items():
            for a in range(h-i+1):
                for b in range(k-j+1):
                    forced=max(0, 7-h-b if not a else 0, 7-k-a if not b else 0)
                    key=(i+a,j+b)
                    nxt[key]=min(nxt.get(key,1000),cost+forced)
                    counts[key]=counts.get(key,0)+ways[i,j]
        table=nxt
        ways=counts
    assert ways[h,k]==comb(h+4,4)*comb(k+4,4)
    return table[h,k],ways[h,k]

def test():
    total=0
    for e in range(10):
        lower,count=zip(*(bound(h,e-h) for h in range(e+1)))
        upper=12-e if e<=6 else 10-e
        assert min(lower)>upper
        total+=sum(count)
        print(e,min(lower),upper,sum(count))
    assert total==92378
    sigma=[0]*1278
    for i in range(1,len(sigma)):
        for n in range(i,len(sigma),i):
            sigma[n]+=i
    runs=[]
    for r in range(6):
        m=next(s for s in range(1,1245) if (-s)%6==r and
               all(sigma[s+i]<2*(s+i) for i in range(34) if i%6!=r))
        runs.append(m)
    assert runs==[1002,1001,226,225,1244,1243]
    print("First starts for 34 sites",runs)
    n=2**34-prod(2**len(range(r,34,6))-1 for r in range(6))
    assert n==2041273663
    print("Words",n)
    obs={0,1,94,95,188,189}
    for d in obs:
        for sign in (-1,1):
            shift=sign*6-d
            assert any(abs(shift+i) in (88,100) for i in obs)
    assert sigma[88]==180 and sigma[100]==217

if __name__=="__main__":
    test()
