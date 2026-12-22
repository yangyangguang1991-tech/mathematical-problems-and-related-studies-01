"""Check the mixed Poisson sign test at lambda=1/4 with rational bounds."""
from fractions import Fraction as F
from math import comb, factorial

K = 20
J = 24
limit = K+J+2
d = [F(1)]
for k in range(1, limit+1):
    d.append(sum(F(comb(k-1, i), i+1)*d[k-1-i] for i in range(k)))
# Multiplying by n! clears the Bernoulli denominators.
a = [1] + [0]*limit
for n in range(1, 61):
    a = [n*a[k] + sum(comb(k, j)*n**j*a[k-j] for j in range(1, k+1))
         for k in range(limit+1)]
    assert a[0] == factorial(n)
    v = [4*n*(d[j+2]-F(a[j+2], a[0]*n**(j+2)))/((j+1)*(j+2))
         for j in range(limit-1)]
    assert v[0] == 1 and v[1] == F(5,3)-F(4,9*n)
    assert all(v[m+1] <= 2*(m+1)*v[m] for m in range(K))
    # Consecutive Taylor polynomials bound exp(-v/4) for every v >= 0.
    lo, hi = [], []
    for m in range(K+1):
        w = sum(v[m+i]*F((-1)**i, 4**i*factorial(i)) for i in range(J))
        lo.append(w)
        hi.append(w+v[m+J]*F(1, 4**J*factorial(J)))
        assert 0 < lo[m] <= hi[m]
    assert hi[1] < 8*lo[0]
    for k in range(2, K+1):
        assert k*(k-1)*lo[k-2] - F(k, 2)*hi[k-1] + lo[k]/16 > 0
print("input sizes", n, "count indices per size", K+1, "strict signs", n*(K+1))
