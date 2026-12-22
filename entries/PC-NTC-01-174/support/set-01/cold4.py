if not __debug__: raise SystemExit("Do not use -O")

from math import gcd
def check(p,w):
    S = (0,p,w)
    for K,steps in [(3,10),(9,4),(27,3)]:
        n = 1 if K==3 else ((K-4)*w-1)//4
        q = (K*max(p,w-p)+w)//3
        states = {tuple(range(n))}
        for _ in range(steps):
            nxt = set()
            for X in states:
                for b in range(4):
                    R = sorted({(3*x+K*i+b-j)//4 for x in X for i in S
                                for j in S if (3*x+K*i+b-j)%4 == 0})
                    assert R
                    if any(R[k+q-1]-R[k]==q-1 for k in range(len(R)-q+1)):
                        continue
                    nxt.add(tuple(x-R[0] for x in R))
            states = nxt
        if states:
            return False
    return True

for w in range(2,21):
    for p in range(1,w//2+1):
        if gcd(p,w)==1 and len({0,p%3,w%3})==len({0,p%4,w%4})==3:
            assert check(p,w)
            print(p,w)
