"""Finite drift certificate. Python 3.11+, no external packages."""
from fractions import Fraction as F
from math import isqrt

K = 5
M = 3**K
H = 2*M
Q = 1 << 14
assert pow(2, H, 3*M) == 1

def valuation(n):
    assert n != 0
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v

def rows(d):
    # State indices for a singleton, a pair, and a pair at the next smaller gap.
    t = 2**d
    for pair in (0, 1):
        for r in range(M):
            record = []
            for e in range(r, 3*M, M):
                choices = []
                for a in (0, 1, 2):
                    b = t*a+e
                    if b % 3 == 1:
                        continue
                    b1 = 2*b//3
                    gain = int(not pair and a == 1)
                    if gain:
                        a1 = (4*a+2)//3
                        j = 2
                    elif pair:
                        a1 = (2*a-(0, 2, 1)[a])//3
                        j = int(a == 0)
                    else:
                        a1 = 2*a//3
                        j = 0
                    choices.append(j*M + (b1 - (t >> gain)*a1) % M)
                assert len(choices) == 2
                record.extend(choices)
            yield tuple(record)

def update(V, transitions):
    return [Q+(1+max(V[a]+V[b], V[c]+V[d], V[e]+V[f]))//2
            for a,b,c,d,e,f in transitions]

def certificate():
    last = [0]*M
    total = 0
    costs = []
    for d in range(1, H+1):
        v = valuation(d)
        if v >= K:
            # The additional 2*(v-K) in future periods is summed separately.
            cost = (8+2*K)*Q
            last = [0]*M
        else:
            V = []
            for r in range(M):
                z = (r+d%2) % M
                s = valuation(z) if z else K
                delay = s if s <= v else v+2
                V.append((4+v+delay)*Q)
            V += [(8+2*v)*Q]*M
            T = list(rows(d))
            assert all(x >= y for x,y in zip(V, update(V+last,T)))
            for _ in range(56):
                V = update(V+last,T)
            assert all(x >= y for x,y in zip(V, update(V+last,T)))
            cost = max(V[M:])
            last = [x-cost for x in V[M:]]
            assert min(last) >= -100*Q and max(last) == 0
            assert max(map(abs,V)) <= 100*Q
        costs.append(cost)
        total += cost
    print("Partial sums in units of 1/16384", [sum(costs[:i]) for i in range(81,H+1,81)])
    rate = F(total,Q*H)+F(1,M)
    print("Period cost", total, "adjusted mean", rate)
    assert rate < F(5204,1000)

def log_bounds(x, terms=48):
    assert x >= 1
    z = (x-1)/(x+1)
    lo = 2*sum(z**(2*j+1)/(2*j+1) for j in range(terms))
    return lo, lo+2*z**(2*terms+1)/((2*terms+1)*(1-z*z))

def constants():
    C = F(661,100)
    l2,u2 = log_bounds(F(2))
    l3,u3 = log_bounds(F(3))
    lb,ub = log_bounds(F(3,2))
    q = 10**20
    sq = F(1+isqrt(73*q*q),q)
    assert sq**2 > 73
    ul = log_bounds((3+sq)/6)[1]
    gap = lb/u2*(C-1/lb)*2*l3-1-C*ul
    rho = (ub/l2-F(2,9))*(C-1/ub)
    power = (C+F(5204,1000)*rho)*u3
    assert lb/u2 > F(2,9) and C > 1/lb
    assert gap > F(24,100000)
    assert rho < F(15031,10000)
    assert power < F(15856,1000)
    print("Gap above 0.00024, spread below 1.5031, exponent below 15.856.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required.")
    certificate()
    constants()
