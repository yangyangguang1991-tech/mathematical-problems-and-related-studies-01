"""Exact first balanced mergers by a compulsory even suffix. Python 3.9+, stdlib only."""
from collections import Counter
from itertools import count
from math import gcd
import json


def order_two(q):
    if q < 3 or gcd(q, 2) != 1:
        raise ValueError("Need an odd q>=3")
    for r in count(1):
        if pow(2, r, q) == 1:
            return r


def step(q, x):
    if x & 1:
        return (q*x + 1) // 2
    return x // 2


def direct(q, X, t):
    x, y = X, X+1
    ox, oy = [], []
    for i in range(t):
        if x & 1:
            ox.append(i)
        if y & 1:
            oy.append(i)
        x, y = step(q, x), step(q, y)
        if x == y and len(ox) == len(oy):
            return dict(q=q, X=X, time=i+1, value=x, count=len(ox),
                        positions_X=ox, positions_Y=oy)
    return None


def enumerate_first(q, Tmax):
    r = order_two(q)
    mod = 1 << r
    limit = Tmax-r
    if limit < 1:
        return [], Counter(), Counter()
    powers = [q**k for k in range(limit+1)]
    inverses = [pow(g, -1, mod) for g in powers]
    prefixes, lifts = Counter(), Counter()
    found = []
    # Complete DFS over n=0,...,Tmax-r and X mod 2^n.
    # x,y are actual states at n for the least representative A and A+1.
    stack = [(0, 0, 0, 1, 0, 0)]
    while stack:
        n, A, x, y, kx, ky = stack.pop()
        prefixes[n] += 1
        if n < limit:
            for bit in (0, 1):
                X = x + bit*powers[kx]
                Y = y + bit*powers[ky]
                stack.append((n+1, A+(bit << n), step(q, X), step(q, Y),
                              kx+(X & 1), ky+(Y & 1)))
        if kx == ky:
            continue
        if kx > ky:
            H, L, h, l = x, y, kx, ky
        else:
            H, L, h, l = y, x, ky, kx
        # A + 2^n B is the only lift making H even on all r suffix steps.
        B = (-H * inverses[h]) % mod
        lifts[n] += 1
        high = H + powers[h]*B
        assert high % mod == 0
        high //= mod
        low = L + powers[l]*B
        # Before the last step the other branch must still need one odd.
        need = h-l
        for _ in range(r-1):
            need -= low & 1
            if not need:
                break
            low = step(q,low)
        if need != 1 or not (low & 1) or step(q, low) != high:
            continue
        root = A + (B << n)
        item = direct(q, root, n+r)
        assert item and item["time"] == n+r and item["count"] == h
        assert item["value"] == high and 0 <= root < (1 << (n+r))
        found.append(item)
    for n in range(limit+1):
        assert prefixes[n] == 1 << n
    assert len({(v["time"],v["X"]) for v in found}) == len(found)
    return sorted(found, key=lambda v: (v["time"],v["X"])), prefixes, lifts


def small_checks():
    for q in (3,5,7,9,11,13,15,17,21,25,29,31,33):
        T = 11
        got = enumerate_first(q,T)[0]
        ref = []
        for t in range(1,T+1):
            for A in range(1 << t):
                d = direct(q,A,t)
                if d and d["time"] == t:
                    ref.append(d)
        assert got == ref, q


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    small_checks()
    print("Small direct cross-check passed.", flush=True)
    for q,T in ((25,37), (29,47)):
        hits, prefixes, lifts = enumerate_first(q,T)
        print(json.dumps(dict(q=q, T=T, order=order_two(q),
                              prefixes_including_empty=sum(prefixes.values()),
                              lifts=sum(lifts.values()), hits=hits), sort_keys=True),
              flush=True)

