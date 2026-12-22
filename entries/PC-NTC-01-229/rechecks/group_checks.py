"""Exhaustive finite tests of the grouped sieve and its local factors."""
from itertools import product, combinations
from fractions import Fraction
from math import prod, comb

def partial(n, d):
    return sum((-1)**j * comb(n, j) for j in range(min(d,n)+1))

def bounds(sizes):
    out = 0
    orders = (2, 4, 6)
    for hits in product(*(range(n+1) for n in sizes)):
        u = [partial(n,d) for n,d in zip(hits,orders)]
        gap = [comb(n,d) for n,d in zip(hits,orders)]
        hi = prod(u)
        lo = hi - sum(gap[j]*prod(u[:j]+u[j+1:]) for j in range(3))
        assert lo <= int(not any(hits)) <= hi
        out += 1
    return out

def exact():
    # Pair the two real signed choices of every local factor by direct expansion.
    primes = (107,109,113,127,131,137,139,149)
    count = 0
    for size in range(1, len(primes)+1):
        for eps in (0,1):
            for drop in (None,) + primes[:size]:
                ps = [p for p in primes[:size] if p != drop]
                h = {p:1-Fraction(4-eps,p-eps) for p in ps}
                event = {p:-Fraction(8,p-eps) for p in ps}
                full = prod(h[p]+event[p] for p in ps)
                total = Fraction(0)
                for j in range(len(ps)+1):
                    term = sum(prod(event[p] if p in subset else h[p] for p in ps)
                               for subset in combinations(ps, j))
                    total += term
                    if j % 2:
                        assert total <= full
                    else:
                        assert total >= full
                assert total == full
                count += 1
    return count

if __name__ == "__main__":
    print("hit profiles", bounds((6,8,10)))
    print("local product comparisons", exact())
