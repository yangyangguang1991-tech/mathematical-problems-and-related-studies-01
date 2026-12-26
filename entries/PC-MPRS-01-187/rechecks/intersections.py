"""Exact checks for the four-power identity and the progression covers."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

if not __debug__:
    raise RuntimeError("Enable assertions.")

def remainder(a, b):
    a = a.copy()
    while len(a) >= len(b):
        m = len(a) - len(b)
        f = a[-1] / b[-1]
        for i, c in enumerate(b):
            a[m+i] -= f*c
        while a and not a[-1]:
            a.pop()
    return a

def monic_gcd(a, b):
    while b:
        a, b = b, remainder(a, b)
    return [c/a[-1] for c in a]

def equation(a, j, q):
    r = (q**j-1)/(q**a-1)
    poly = [F(0)]*(j+1)
    poly[0], poly[a], poly[j] = r-1, -r, F(1)
    return poly

count = 0
for q in map(F, ("1/3", "2/3", "3/2", "2", "7/3")):
    for a, b, c in combinations(range(1, 16), 3):
        g = gcd(a, b, c)
        expected = [F(0)]*(2*g+1)
        expected[0], expected[g], expected[-1] = q**g, -(1+q**g), F(1)
        assert monic_gcd(equation(a, b, q), equation(a, c, q)) == expected
        count += 1
print("Monic polynomial gcds checked", count)
for d in (3, 4):
    p = [-1]*d+[1]
    # Multiply by T-1 using ascending coefficient order.
    prod = [x-y for x, y in zip([0]+p, p+[0])]
    assert prod == [1]+[0]*(d-1)+[-2, 1]
for n in range(1, 3001):
    covered = {3*j+r for j in range((n+2)//3) for r in (0,4,5)}
    assert set(range(n))-covered <= {1,2}
    if n % 3 == 1 and n > 1:
        k = n//3
        core = {3*j+r for j in range(k-1) for r in (0,4,5)}
        assert len(core) == 3*(k-1) and core <= set(range(n))
        assert len(set(range(n))-core) == 4
print("Two polynomial identities and 3000 cover lengths checked")
