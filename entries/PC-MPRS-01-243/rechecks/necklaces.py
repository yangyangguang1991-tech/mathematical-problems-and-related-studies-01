"""Outward enclosures for the binary-necklace series through degree 160."""
from fractions import Fraction as F
from math import comb

D = 160
S = 10**70
counts = [0]
lower, upper = [S] + [0]*D, [S] + [0]*D
exact = [F(1)] + [F(0)]*4
for j in range(1, D+1):
    num = 2**j - sum(t*counts[t] for t in range(1, j) if j % t == 0)
    assert num > 0 and num % j == 0
    nj = num // j
    counts.append(nj)
    for k in range(D, j-1, -1):
        for i in range(1, min(nj, k//j)+1):
            a, q = comb(nj, i), (2**j-1)**i
            lower[k] += lower[k-i*j]*a // q
            upper[k] += (upper[k-i*j]*a + q-1) // q
            if k <= 4:
                exact[k] += exact[k-i*j]*F(a, q)
assert exact == [1, 2, F(4,3), F(20,21), F(116,105)]
assert sum(exact)-4 == F(251,105)
u = v = pos = neg = 0
for k, (a, z) in enumerate(zip(lower, upper)):
    assert 0 <= a <= z
    u += a
    v += z
    if k != 4:
        assert S <= u-k*S and 1000*(v-k*S) < 2386*S
    pos += max(z-S, 0)
    neg += max(S-a, 0)
assert 2382*S < 1000*(u-D*S) <= 1000*(v-D*S) < 2383*S
assert 1000*pos < 1469*S and 1000*neg < 99*S
assert 5*10**7*F(5,6)**160 < F(1,10000)
assert 5*10**7*60*F(85,100)**300 < F(1,10000)
assert 24*300**3*10**5 < 55*2**50
print("prefix", *exact, "s4", sum(exact)-4)
print("s160 lower millionths", (u-D*S)*10**6 // S)
print("positive and negative sums upper millionths",
      (pos*10**6+S-1)//S, (neg*10**6+S-1)//S)
