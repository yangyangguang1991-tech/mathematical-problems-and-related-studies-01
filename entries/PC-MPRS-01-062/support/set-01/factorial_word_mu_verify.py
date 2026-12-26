"""Verify the factorial word certificate in papers/support-01.md, Python >=3.8."""
from fractions import Fraction
from math import factorial

P = 101
H = (25, 35, 50, 61, 62, 65, 74, 94, 125)
D = (57, 72, 102, 124, 189, 192, 201, 221, 277)
delta = (0, 0, 1, 0, 2)
eps = ((1, 0), (0, 1), (-1, 0), (0, -1))
t = [0] * (max(H) + max(D) + 1)
for n in range(1, len(t)):
    u,r = divmod(n,5)
    t[n] = (t[u] + u + delta[r]) % 4
    if n >= 2:
        z = factorial(n)
        while z % 10 == 0: z //= 10
        assert z % 10 == (6,2,4,8)[t[n]]
assert H[-1] == 5*H[0]
assert max(Fraction(d,h) for h,d in zip(H,D[1:])) == Fraction(189,61)

def rank_certificate(j,h,d):
    # Column-basis elimination, different from row elimination used for discovery.
    # Each new pivot column is reduced against earlier pivots and normalised.
    basis = {}
    rows = 2*(h+1)
    for col in range(d):
        v = [v%P for r in range(h+1)
             for v in eps[(t[col+r]+j*(col+r)) % 4]]
        for row in range(rows):
            if not v[row]: continue
            if row not in basis:
                inv = pow(v[row],-1,P)
                basis[row] = [(a*inv) % P for a in v]
                break
            factor = v[row]
            prev = basis[row]
            v[row:] = [(u-factor*w) % P for u,w in zip(v[row:],prev[row:])]
        if len(basis)==rows:
            return col+1
    raise AssertionError((j,h,d,len(basis),rows))

for h,d in zip(H,D):
    ends = [rank_certificate(j,h,d) for j in range(4)]
    print(h,d,*ends)
print('mu upper bound', 1+Fraction(189,61))
