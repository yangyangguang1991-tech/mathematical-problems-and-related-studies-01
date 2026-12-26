"""Exact checks for several ranked gaps, affine corrections and periodic tests."""
from collections import defaultdict,Counter
from fractions import Fraction as F
from math import gcd,lcm
from functools import lru_cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'support'/'set-01'))
import profile


@lru_cache(None)
def table(c):
    sums = defaultdict(set)
    for x in range(1,c):
        if gcd(x,c)==1:
            s=x+pow(x,-1,c)
            sums[s%c].add(s)
    return {t:sorted(ss) for t,ss in sums.items()}


def groups(n,C):
    return [(c,row) for c in range(2,C+1) if (row:=table(c).get(n%c))]


def compare(n,t):
    """Use the finite threshold rule to count strict and weak exceedances."""
    if t>=F(1,2):
        return 0,0
    A = (t.denominator-1)//t.numerator
    delta=F(1,A)-t
    C=2//delta+1
    assert n>2*C*(C+1) and n*t>1 and n*delta>4
    g=groups(n,C)
    gt=ge=0
    for i,(a,first) in enumerate(g):
        if a>A:
            break
        if i+1==len(g):
            gt+=1
            ge+=1
        else:
            b,second=g[i+1]
            gap=n*(F(1,a)-F(1,b))+F(second[0],b)-F(first[-1],a)
            gt+=int(gap>n*t)
            ge+=int(gap>=n*t)
    return gt,ge


def direct(n):
    pts={0}
    for c in range(2,n-1):
        for s in table(c).get(n%c,()):
            if s<n:
                pts.add((n-s)//c)
    a=sorted(pts)
    return a,sorted((j-i for i,j in zip(a,a[1:])),reverse=True)


def check_marks():
    import marked_profile as mp
    for par in ['odd','even']:
        assert mp.marked_probability(par,{35:2})[0]==F(2,35)
        assert mp.marked_probability(par,{35:2},{5:'infinity',7:'infinity'})[0]==F(96,119)
        for e in range(1,15):
            assert mp.marked_probability(par,{35:2},{5:e})[0]==0
    count=0
    for p,maximum in [(2,11),(3,7),(5,5),(7,4)]:
        for depth in range(1,maximum):
            d=p**depth
            c=p*d
            exact=set(i for i in range(c) if i%d in table(d) and i not in table(c))
            for e in range(1,depth+2):
                a=p**e
                ok=Counter(i%a for i in exact)
                for r in range(a):
                    assert mp.local_fiber(p,e,r,depth)==F(ok[r],c//a)
                    count+=1
    return count


def run():
    affine=threshold=0
    for n in range(4,301):
        pts,gaps=direct(n)
        for i,m in enumerate(pts):
            info=profile.next_wait(n,m)
            assert info['internal'] and info['next']==(pts[i+1] if i+1<len(pts) else None)
        for c in range(2,13):
            if 2*c*(c+1)>=n:
                continue
            g=groups(n,c)
            for (a,first),(b,second) in zip(g,g[1:]):
                low=(n-second[0])//b
                high=(n-first[-1])//a
                assert pts[pts.index(low)+1]==high
                assert high-low==n*(F(1,a)-F(1,b))+F(second[0],b)-F(first[-1],a)
                affine+=1
    # Larger denominators above floor(1/t) are necessary to detect
    # the successor but can be dispensed with past the cutoff.
    for n in [620,637,699,712,735,768,802,825,937,1008,1030,1132,1234]:
        _,gaps=direct(n)
        for t in [F(1,4),F(1,3),F(3,10),F(2,7),F(7,20),F(3,8),F(1,2)]:
            if t<F(1,2):
                A=(t.denominator-1)//t.numerator
                C=2//(F(1,A)-t)+1
                if n<=2*C*(C+1):
                    continue
            assert compare(n,t)==(sum(x>t*n for x in gaps),sum(x>=t*n for x in gaps))
            threshold+=1
    print('Affine gap comparisons including repeated prefixes',affine)
    print('Strict and weak threshold pairs',threshold)
    print('Finite local conditional weights',check_marks())
    print('Mark at 35, both parities, unconditional and conditional',F(2,35),F(96,119))


if __name__=='__main__':
    run()
