"""Independent test by interpolation and two by two minors.

Requires python-flint 0.8.0. Run with Python assertions enabled.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, prod, lcm
from flint import fmpz_poly

X = fmpz_poly([0, 1])

def interpolation(A, b):
    # A functional killing low-degree polynomial columns.
    weights = [Fraction(-prod(b-j for j in A if j != i),
                        prod(i-j for j in A if j != i)) for i in A]
    scale = lcm(*(w.denominator for w in weights))
    c = [0] * (b + 1)
    c[b] = scale
    for i,w in zip(A, weights):
        c[i] = int(scale * w)
    assert all(sum(c[i] * i**m for i in A+(b,)) == 0
               for m in range(len(A)))
    return fmpz_poly(c)

def remove(p, q):
    while True:
        a, b = divmod(p, q)
        if b:
            return p
        p = a

def test(B,d):
    distinct = set()
    count = residual = 0
    k = 5 - d
    powers = [X**m-1 for m in range(2,B+1)]
    def stripped(p):
        assert p
        c = p.coeffs()
        start = next(j for j,t in enumerate(c) if t)
        p = fmpz_poly(c[start:])
        return remove(remove(p, X-1), X+1)
    for stem in combinations(range(1,B-d), k-1):
        A = (0,)+stem
        I = range(A[-1]+1,B+1)
        H = {b:interpolation(A,b) for b in I}
        if d == 1:
            W = {b:stripped(H[b]) for b in I}
        else:
            # The Euler derivative X d/dX differs by a unit on X != 0.
            K = {b:h.derivative() for b,h in H.items()}
            W = {(a,b):stripped(H[a]*K[b]-K[a]*H[b])
                 for a,b in combinations(I,2)}
        for group in combinations(I,d+1):
            count += 1
            if d == 1:
                a,b = group
                g = W[a].gcd(W[b])
            else:
                a,b,c = group
                g = W[a,b].gcd(W[b,c])
                if g.degree() > 0:
                    g = g.gcd(W[a,c])
            if g.degree() == 0:
                continue
            residual += 1
            g = g // g.content()
            key = tuple(map(int,g.coeffs()))
            if key in distinct:
                continue
            distinct.add(key)
            for q in powers:
                h = g.gcd(q)
                while h.degree() > 0:
                    g = g // h
                    h = g.gcd(h)
                if g.degree() == 0:
                    break
            assert g.degree() == 0, (A,group,g)
    assert count == comb(B,5)
    return (count,residual,len(distinct))

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    for d in (1,2):
        result = test(48,d)
        print("d", d, "sets, nonconstant residuals, distinct residuals", result, flush=True)
        assert result == ((1712304,5323,11) if d == 1 else (1712304,98504,27))
