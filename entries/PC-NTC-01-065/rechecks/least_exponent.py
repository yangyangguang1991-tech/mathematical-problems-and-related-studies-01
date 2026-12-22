"""Search all squarefree bases for k through 2309 using exact cutoffs."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
import csv

def squarefree_max(b):
    m=b
    largest=1
    p=2
    while p*p<=m:
        if m%p==0:
            largest=p
            m//=p
            if m%p==0:
                return 0
        p+=1
    return max(m,largest)

@lru_cache(None)
def blocks(p):
    q=p
    while q*p<=200000:
        q*=p
    tab=[0]*q
    for x in range(1,q):
        a,r=divmod(x,p)
        tab[x]=tab[a]+r
    return q,tab

def digit_sum(n,p):
    q,tab=blocks(p)
    total=0
    while n:
        n,r=divmod(n,q)
        total+=tab[r]
    return total

def candidates(cap):
    for b in range(2,32768):
        p=squarefree_max(b)
        if not p or p*p>=b:
            continue
        u=b//p
        d=b
        # u^k < 2^(bit_length(u)*k).
        while d//b<=cap:
            hi=min(d-1,cap)
            if d*(p.bit_length()-1)>=u.bit_length()*hi:
                break
            target=p**d
            if u**hi<target:
                break
            lo=d//b
            while lo<hi:
                mid=(lo+hi)//2
                if u**mid>=target:
                    hi=mid
                else:
                    lo=mid+1
            power=u**lo
            for k in range(lo,min(d-1,cap)+1):
                yield b,p,k,d,power
                power*=u
            d*=b

def main():
    tested=Counter()
    found=[]
    for b,p,k,d,n in candidates(2309):
        tested[b]+=1
        s=digit_sum(n,p)
        alpha=(s-1)//(p-1)
        if alpha>=d:
            found.append((k,b,p,s,alpha))
    found.sort()
    with Path(__file__).with_name("exceptions.csv").open(encoding="ascii",newline="") as fp:
        rows=csv.reader(fp)
        assert next(rows)==["k","base","largest_prime","digit_sum","alpha"]
        assert found==[tuple(map(int,r)) for r in rows]
    assert len(tested)==186 and sum(tested.values())==55170
    assert len(found)==242 and found[0]==(2057,2310,11,23250,2324)
    assert found[1][0]>2057
    assert Counter(t[1] for t in found)=={2310:236,2145:6}
    print("bases, pairs, exceptions",len(tested),sum(tested.values()),len(found))
    print("least k, base, prime, digit sum, difference",found[0])
    print("exceptions by base",sorted(Counter(t[1] for t in found).items()))
    print("first ten",found[:10])
    print("last five",found[-5:])
    assert (2309,2310,11,25700,2569) in found

if __name__=="__main__":
    main()
