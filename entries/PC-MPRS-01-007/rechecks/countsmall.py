"""Exhaust all sets containing 1 in each prime field below 23."""
from itertools import combinations

def sizes(a, p):
    inv = {v: pow(v, -1, p) for v in a}
    return (len({(x+y) % p for x in a for y in a}),
            len({(x-y) % p for x in a for y in a}),
            len({x*y % p for x in a for y in a}),
            len({x*inv[y] % p for x in a for y in a}))

def check(p):
    total = 0
    for j in range(p-1):
        for rest in combinations(range(2, p), j):
            a = (1,)+rest
            s, d, u, v = sizes(a, p)
            assert s <= d or u <= v, (p, a)
            total += 1
    assert total == 2**(p-2)
    print(p, total)
    return total

if __name__ == "__main__":
    counts = [check(p) for p in (2,3,5,7,11,13,17,19)]
    assert sum(counts) == 166443
