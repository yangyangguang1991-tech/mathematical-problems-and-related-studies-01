"""Test the earlier recurrence threshold with independent direct prefix averages."""
from pathlib import Path
import sys
from fractions import Fraction as F
from itertools import combinations
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"support"/"set-01"))
import finite

def earlier(a, B):
    m, ell = a+1, 2*a+1
    k = h = 0
    while m**(h+1) <= B:
        h += 1
    while B*m**k >= ell**k:
        k += 1
    return h,k,k+h+1

def raw_range(a,starts,n):
    ell,m=2*a+1,a+1
    num=0
    for x in range(ell**n):
        counts=[]
        for u in starts:
            y=x+u
            count=0
            for _ in range(n):
                j=y%ell
                if j:
                    count+=1
                    v=m*y
                    y=(v+((-v+a)%ell)-a)//ell
                else:
                    y//=ell
            counts.append(count)
        num+=max(counts)-min(counts)
    return F(num,ell**n)

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    finite.dimensions=earlier
    vals=finite.test()
    print("Pair transitions, family cases, prefix count",vals["pair_steps"],vals["tests"],vals["prefixes"])
    a=3
    totals=[]
    for j in (1,2,3,4,5,8):
        x=finite.evaluate(a,[0,j],2)[0]
        totals.append(x)
    assert totals == [F(2,5),F(3,5),F(23,35),F(179,245),F(183,245),F(611,735)]
    print("Pair expectations", [str(x) for x in totals])
    tested=words=0
    for a,B in ((1,1),(1,2),(1,3),(2,1),(2,2),(3,1)):
        l=2*a+1
        for size in range(B):
            for rest in combinations(range(1,B),size):
                shifts=(0,)+rest+(B,)
                h,k,N=earlier(a,B)
                limit=finite.evaluate(a,shifts,1)[0]
                assert (limit*(l-1)*(a+2)*l**N).denominator==1
                res=[limit-raw_range(a,shifts,j) for j in range(N,N+3)]
                words+=sum(l**j for j in range(N,N+3))
                assert l*l*res[2]-a*l*res[1]+(a-1)*res[0]==0
                tested+=1
    print("Direct recurrence checks, words", tested, words)

if __name__=="__main__":
    main()
