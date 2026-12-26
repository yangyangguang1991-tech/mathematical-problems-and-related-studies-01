"""Verify small binary budgets by exhaustive word search and audit the larger score."""
from functools import cache
from fractions import Fraction as Q
from math import erfc, log, sqrt

def words(y, t, score=0):
    # A black block is determined by the valuation of the pair endpoint.
    yield score
    if t < 3:
        return
    yield from words((3*y+1)//2, t-1, score)
    z = 3*y//2+1
    if z%2 == 0:
        b = (z & -z).bit_length()-1
        if b+2 <= t:
            yield from words((3**b*(z >> b)-1)//2, t-b-2, score+1)

@cache
def best(t,y,pair):
    if not t:
        return -1 if pair else 0
    q = (1 << (t-1))-1
    if not pair:
        return max(best(t-1,((3*y+1)//2)&q,False),
                   best(t-1,(3*y//2+1)&q,True))
    x = -1 if y%2 else best(t-1,(3*y//2)&q,True)
    if t >= 2 and y%4 == 2:
        x = max(x, 1+best(t-2,((3*y-2)//4)&(q >> 1),False))
    return x

def small(h):
    n = 0
    for t in range(1,h+1):
        for y in range(1 << t):
            counts = set(words(y,t))
            assert counts == set(range(best(t,y,False)+1))
            n += 1
    print("Small inputs and budgets", n)
    r,s = 233,1000
    def choose(t,y):
        own = (s*best(t,y,False)-r*t) << (h-t)
        if t==h:
            return own
        return max(own, choose(t+1,y)+choose(t+1,y+(1 << t)))
    print("Score at depth", h, choose(1,0)+choose(1,1))

def large():
    hist = [60,3768,66410,807364,7928462,61329436,317425194,566998210,117252554,1929342,1024]
    assert sum(hist) == 2**30
    assert hist[-1] == 2**10
    assert sum((1000*j-233*30)*a for j,a in enumerate(hist)) <= 1255928852
    assert 30*1000*2**30 < 2**63
    print("Large histogram size and arithmetic bounds checked.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    small(14)
    large()
    def check(z,lo,hi):
        b = sum(2*z**(2*j+1)/(2*j+1) for j in range(16))
        assert lo < b < b+2*z**33/33/(1-z*z) < hi
    am,ap,lm,lp,rho = [Q(k,10**8) for k in
                       [40546510,40546511,109861228,109861229,23303898]]
    check(Q(1,5),am,ap)
    check(Q(1,2),lm,lp)
    assert Q(233,1000)+Q(1255928852,30*1000*2**30) > rho
    assert (11*am-2*lp)*rho/(9*ap*(ap-lm*rho)) > Q(9669702,10**7)
    V = (2/27)/(log(1.5)-(2/9)*log(2))
    print("Certified lower bounds", "0.23303898", "0.9669702")
    print("Theoretical row", [round(erfc(m/(2*sqrt(log(2)*V))),5) for m in (0.25,0.5,1,2)])
