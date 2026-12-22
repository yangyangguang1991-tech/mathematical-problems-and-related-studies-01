"""Direct tuple recurrence for the small quaternary seeds."""
from math import gcd
if not __debug__:
    raise SystemExit("Enable assertions.")
def test(p,w,K):
    S = (0,p,w)
    width = 1 if K==3 else ((K-4)*w-1)//4
    target = (K*max(p,w-p)+w)//3
    def passed(x):
        return any(x[j+target-1]-x[j]+1==target for j in range(len(x)-target+1))
    layers={tuple(range(width))}
    for t in range(21):
        layers={x for x in layers if not passed(x)}
        if not layers:
            return t
        more=set()
        for x in layers:
            z={3*i+K*a-b for i in x for a in S for b in S}
            for beta in range(4):
                shift=sorted((v+beta)//4 for v in z if (v+beta)%4==0)
                assert shift
                more.add(tuple(a-shift[0] for a in shift))
        layers=more
    raise AssertionError((p,w,K))
for w in range(2,21):
    for p in range(1,w//2+1):
        if gcd(p,w)==1 and len({0,p%3,w%3})==len({0,p%4,w%4})==3:
            print(p,w,*(test(p,w,K) for K in (3,9,27)))
