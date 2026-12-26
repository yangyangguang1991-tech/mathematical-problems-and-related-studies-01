"""Exact, bounded checks for PC-MPRS-01-141-N50 using only Python 3.11+ standard library."""
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations
import sys

if not __debug__:
    sys.exit("Assertions are required. Do not use optimization.")


def admissible(pairs, grid):
    # The open-interval sum hits grid iff some lower sum < grid has upper sum > grid.
    top = [-1] * grid
    top[0] = 0
    for q in range(grid):
        if top[q] < 0:
            continue
        for l,r in pairs:
            if q+l < grid:
                top[q+l] = max(top[q+l],top[q]+r)
    return max(top) <= grid


def systems(start, scale, k):
    for l in range(start,scale):
        for r in range(l+1,scale+1):
            yield [(l,r)]
            if k > 1:
                for t in systems(r,scale,k-1):
                    yield [(l,r)] + t


def check_grid():
    n = ok = ties = 0
    for g in range(2,17):
        for a in systems(1,g,4):
            n += 1
            if not admissible(a,g):
                continue
            ok += 1
            b = Q(a[-1][1],g)
            val = sum(Q(r-l,l) for l,r in a)
            assert val <= b
            m = len(a)/b
            model = (m.denominator == 1 and
                     all((Q(l,g),Q(r,g)) == (j/(m+1),j/m)
                         for j,(l,r) in enumerate(a,1)))
            assert (b==val) == model
            ties += model
    print('PC-MPRS-01-141 grid families:',n,'admissible:',ok,'equality:',ties)


def runs(a):
    out=[]
    for v in a:
        if out and out[-1][1]+1 == v:
            out[-1] = (out[-1][0],v)
        else:
            out.append((v,v))
    return out


def discrete_model(D, blocks):
    p,q = blocks[0]
    d = q-p+1
    if D % (q+1):
        return False
    m = D//(q+1)
    return (1 <= len(blocks) <= m and D == m*(1+(m+1)*d)
            and all(pair == (j*(1+m*d),j*(1+(m+1)*d)-1)
                    for j,pair in enumerate(blocks,1)))


def check_discrete(D,a):
    B = a[-1]
    intervals = runs(a)
    n = len(intervals)
    H = sum(Q(1,k) for k in a)
    runval = sum(Q(q+1-p,p) for p,q in intervals)
    correction = sum(Q((q+1-p)*(q-p),2*B*(B-1)) for p,q in intervals)
    assert B < D and a[0] > 1
    assert H + Q(len(a)-n,B*(B-1)) <= H + correction <= runval
    assert (D+1)*runval <= B+1-n and H < Q(B,D)
    eq = (D+1)*runval == B+1-n
    exact = (D+1)*H == B+1-n
    assert eq == discrete_model(D,intervals), (D,a)
    assert exact == (len(a)==1 and D==B*B-1), (D,a)
    return eq, exact


def add_coin(dp,a,D):
    # dp[s] is the largest number of terms representing s; -1 means unreachable.
    out = dp[:]
    for s in range(a,D+1):
        if out[s-a] >= 0:
            out[s] = max(out[s],out[s-a]+1)
            if out[s]+s > D:
                return None
    return out


def exhaustive_discrete():
    counts = Counter()
    for D in range(1,29):
        def extend(prefix,dp):
            for a in range(prefix[-1]+1 if prefix else 1,D+1):
                t = add_coin(dp,a,D)
                if t is None:
                    # All extensions of a forbidden prefix contain its witness.
                    counts['rejected'] += 1 << (D-a)
                    continue
                new = prefix + (a,)
                eq,ex = check_discrete(D,new)
                counts['admitted'] += 1
                counts['runs'] += eq
                counts['sums'] += ex
                extend(new,t)
        extend((),[0]+[-1]*D)
        assert counts['admitted']+counts['rejected'] == 2**(D+1)-D-2
        if D == 16:
            assert counts['admitted'] == 802
    print('PC-MPRS-01-135 nonempty subsets covered with monotone pruning:',counts['admitted']+counts['rejected'])
    print('PC-MPRS-01-135 avoiding:',counts['admitted'],'run equality:',counts['runs'],'harmonic equality:',counts['sums'])


def exhaustive_bridge():
    count=0
    for D in range(1,12):
        for n in range(1,D+1):
            for a in combinations(range(1,D+1),n):
                dp=[0]+[-1]*D
                for c in a:
                    dp=add_coin(dp,c,D)
                    if dp is None:
                        break
                pairs=[(D*k,(D+1)*(k+1)) for k in a]
                assert admissible(pairs,D*(D+1)) == (dp is not None)
                count+=1
    print('PC-MPRS-01-135 independent grid-to-integer equivalences:',count)


def min_cost(parts, goal):
    # Minimum scalar product over partitions of goal with the given part costs.
    ans=[0]
    for i in range(1,goal+1):
        ans.append(min(ans[i-k]+parts[k-1] for k in range(1,min(len(parts),i)+1)))
    return ans[-1]


def stability_tests():
    from itertools import product
    from math import lcm
    nc=nleft=nright=0
    for m in range(1,8):
        C=lcm(*range(1,m+1))
        for n in range(1,m+1):
            for v in product(range(-2,3),repeat=n):
                if not any(v):
                    continue
                nc+=1
                cost=sum((C//j)*a for j,a in enumerate(v,1))
                if min_cost(v,m+1)>=0:
                    assert cost>0
                    nleft+=1
                if min_cost(v,m)>=0:
                    assert (m+1)*cost-C*v[-1]>0
                    nright+=1
    for k in range(3,65):
        eps=Q(1,2**k)
        assert 1-(1/(Q(1,2)+eps)-1)==4*eps/(1+2*eps)
    print('PC-MPRS-01-137 test vectors:',nc,'lower cone:',nleft,'upper cone:',nright,'linear examples:',62)


def extremal_tests():
    z=c=0
    for m in range(1,33):
        for r in range(1,m+1):
            model=[(j*m,j*(m+1)) for j in range(1,r+1)]
            assert admissible(model,m*(m+1))
            c+=1
    for m in range(1,13):
        for d in range(1,5):
            D=m*(1+(m+1)*d)
            a=[]
            dp=[0]+[-1]*D
            for r in range(1,m+1):
                for coin in range(r*(1+m*d),r*(1+(m+1)*d)):
                    a.append(coin)
                    dp=add_coin(dp,coin,D)
                    assert dp is not None
                assert check_discrete(D,a)[0]
                z+=1
    print('PC-MPRS-01-141 explicit equality families:',c,'PC-MPRS-01-135 run extremizers:',z)



def compare_objectives():
    from math import prod
    b=(Q(1,4),Q(7,20),Q(13,20))
    peak=(Q(2,9),Q(1,3),Q(5,9))
    other=(Q(99,400),Q(1,3),Q(101,200))
    def f(x):
        return x*max(Q(1,3),1-3*x)*(1-2*x)
    assert [f(x) for x in (Q(13,60),Q(2,9),Q(1,4))] == [Q(1547,36000),Q(10,243),Q(1,24)]
    assert Q(10,243)<min(Q(1547,36000),Q(1,24))
    def objectives(u):
        return prod(r/l for l,r in zip(u,b)), sum(r/l-1 for l,r in zip(u,b))
    assert objectives(peak)==(Q(22113,16000),Q(69,200))
    assert max(Q(21,16),Q(273,200),Q(65,48),Q(13,10)) < objectives(peak)[0]
    assert objectives(other)[1]==Q(1,99)+Q(1,20)+Q(29,101)>objectives(peak)[1]
    for u in [peak,other]:
        grid=3600
        assert all((k*grid).denominator==1 for k in u+b)
        assert admissible([(int(l*grid),int(r*grid)) for l,r in zip(u,b)],grid)
    print('PC-MPRS-01-145: exact products, bounds for all endpoint subsets and the reversal verified.')


def variable_windows():
    cases=0
    for D in range(1,9):
        from itertools import product
        for letters in product(range(3),repeat=D):
            if not any(letters):
                continue
            cases+=1
            # 0 denotes absence. 1 and 2 are the two possible widths.
            pairs=[(a,c) for a,c in enumerate(letters,1) if c]
            length=[-1]*(D+1)
            length[0]=0
            for a,c in pairs:
                for q in range(a,D+1):
                    if length[q-a]>=0:
                        length[q]=max(length[q],length[q-a]+c)
            fits=not any(q+v>D for q,v in enumerate(length))
            dp=[0]+[-1]*D
            for a in sorted({i for a,c in pairs for i in range(a,a+c)}):
                dp=add_coin(dp,a,D)
                if dp is None:
                    break
            assert fits==(dp is not None)
    print('PC-MPRS-01-135 variable-width reduction verified for',cases,'nonempty width assignments.')


if __name__ == '__main__':
    check_grid()
    stability_tests()
    exhaustive_bridge()
    exhaustive_discrete()
    extremal_tests()
    compare_objectives()
    variable_windows()
    print('All exact finite checks passed. See the proofs for the unbounded statements.')
