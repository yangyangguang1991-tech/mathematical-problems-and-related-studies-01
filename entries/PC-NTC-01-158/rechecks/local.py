"""Finite checks for the time comparison and the dyadic interpolation."""
from collections import Counter
from fractions import Fraction
from math import comb, factorial
from functools import cache

def step(s, j):
    h, D = s
    i = (D + j) % 2
    g = h + i - j
    if g < 0:
        return 1, (1 - 3*D)//2
    a = (3**i*D + i - 3**g*j)//2
    return g, (a if g else abs(a))

def masses(T):
    pool = {(0, 1): 1}
    ans = []
    for t in range(1, T+1):
        rem = T-t
        bounds = [(2**rem-1)*3**h for h in range(rem+1)]
        follow = Counter()
        for s, w in pool.items():
            for j in range(2):
                h, D = step(s, j)
                if h <= rem and abs(D) <= bounds[h]:
                    follow[h, D] += w
        ans.append(follow.pop((0, 0), 0))
        pool = follow
    return ans

# OEIS A398793, revision 19, indices 1 through 35. Index n uses time n+1.
reference = [0,1,1,2,2,3,4,6,11,19,34,60,106,190,341,623,1148,2124,3963,7451,14072,26699,50913,97379,186769,359164,692079,1336125,2583668,5002992,9701007,18831364,36594031,71181933,138581314]
a = masses(36)
assert a[0] == 0 and a[1:] == reference
print("Times 1 through 36:", a)

def iterate(u, h, t):
    for _ in range(t):
        i = u % 2
        u = (3**i*u + i)//2
        h += i
    return u, h

def relation(x, y):
    (u, h), (v, k) = sorted((x, y), key=lambda z: (z[1], z[0]))
    return k-h, v-3**(k-h)*u

@cache
def kernel(s, t):
    if not t:
        return Counter({s: 1})
    return kernel(step(s, 0), t-1) + kernel(step(s, 1), t-1)

def coupling():
    total = 0
    for h in range(3):
        for D in range(-7 if h else 0, 8):
            s = h, D
            for d in range(1, 5):
                for L in range(1, 7):
                    joint = Counter()
                    for (g, E), w in kernel(s, d).items():
                        twins = Counter()
                        for u in range(1 << L):
                            x = iterate(u, 0, L)
                            y = iterate(3**h*u+D, h, L)
                            z = iterate(3**g*u+E, g, L)
                            left, right = relation(x, y), relation(x, z)
                            assert y != z or left == right
                            twins[relation(y, z)] += 1
                            joint[left, right] += w
                            total += 1
                        assert twins == kernel(relation((D, h), (E, g)), L)
                    lefts, rights = Counter(), Counter()
                    for (x, y), w in joint.items():
                        lefts[x] += w
                        rights[y] += w
                    assert lefts == Counter({x: w*2**d for x, w in kernel(s, L).items()})
                    assert rights == kernel(s, L+d)
    return total
print("Coupled trajectories:", coupling())

def polynomials(p):
    # coefficients of log(1+X)^i modulo X^p
    q = [1]+[0]*(p-1)
    for i in range(1, p):
        q = [sum(q[v-u]*Fraction((-1)**(u-1), u) for u in range(1, v+1))
             for v in range(p)]
        assert not any(q[:i]) and q[i] == 1
        for v in range(p):
            left = sum(q[t]*comb(t, v-t)*2**(2*t-v) for t in range((v+1)//2, v+1))
            assert left == 2**i*q[v]
            # Apply Q_i(Delta_1) to x^v at zero.
            value = sum(q[t]*sum((-1)**(t-j)*comb(t, j)*j**v for j in range(t+1))
                        for t in range(v+1))
            assert value == (factorial(v) if v == i else 0)
    return (p-1)*p
print("Coefficient pairs checked:", sum(polynomials(6*j+2) for j in range(1, 6)))
