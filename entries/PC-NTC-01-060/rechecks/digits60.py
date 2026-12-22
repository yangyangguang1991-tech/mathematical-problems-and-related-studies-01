"""Compare orbit formulas with period-space elimination, using exact integers."""
from math import gcd, lcm
from functools import reduce


def rank(cols):
    base = {}
    for v in cols:
        while v and min(v) in base:
            j = min(v)
            b = base[j]
            w = {i: b[j] * v.get(i, 0) - v[j] * b.get(i, 0)
                 for i in set(v) | set(b)}
            d = reduce(gcd, w.values(), 0) or 1
            v = {i: t // d for i, t in w.items() if t}
        if v:
            base[min(v)] = v
    return len(base)


def norm(t, r):
    while t % r == 0:
        t //= r
    return t


def digits(p):
    r = 2 * p
    w = [i * i - 7 * i + 10 for i in range(r)]
    odd = lambda j: j if j % 2 else j + p
    for n in range(1, 20001):
        d = norm(n, r) % r
        j = d % p
        value = w[p] + (w[odd(j)] - w[p] if j else 0)
        if n % 2 == 0:
            k = norm(n // 2, r) % p
            if k:
                value += w[2 * k] - w[odd(2 * k % p)]
        assert value == w[d]


def test(p, exps):
    r = 2 * p
    h = lcm(*exps)
    N = r * h
    c = []
    for j in range(1, h + 1):
        col = dict.fromkeys(range(j, N + 1, h), 1)
        col[r * j] = col.get(r * j, 0) - 1
        c.append({i: a for i, a in col.items() if a})
    assert rank(c) == h
    ns = [len({norm(m * 2**i, r) for m in exps for i in range(k + 1)})
          for k in range(3)]
    a, b, d = ns
    for mod, nonzero, expected in [(r, True, (p - 1) * b),
                                   (p, False, (p - 2) * a + b),
                                   (r, False, (p - 2) * b + d)]:
        cols = [dict.fromkeys(range(m * j, N + 1, m * mod), 1)
                for m in exps for j in range(1, mod + 1 - int(nonzero))]
        assert rank(c + cols) - h == expected
    return 3


if __name__ == "__main__":
    runs = 0
    for p in (3, 5, 7, 11, 13):
        digits(p)
        for ms in [(1,), (1, 2), (1, 4), (1, 2, p, 2 * p),
                   (2, 3, 6), (1, 4, 8, 16), (1, 2, 4, p)]:
            runs += test(p, ms)
    print("coefficient checks", 5 * 20000)
    print("quotient ranks", runs)
    mat = [[pow(i, j, 10) - 5 for j in range(1, 5)] for i in (1, 3, 7, 9)]

    def det(rows):
        if not rows:
            return 1
        return sum((-1) ** j * x * det([v[:j] + v[j + 1:] for v in rows[1:]])
                   for j, x in enumerate(rows[0]))

    assert det(mat) == -2048
    print("decimal determinant", det(mat))

    pair = (0, 1)
    zeros = []
    for n in range(1, 15001):
        u, v = pair
        pair = (v, (u + v) % 100000)
        if n == 7500:
            assert pair == (90000, 45001)
        if pair[0] % 10000 == 0:
            zeros.append(n)
    assert zeros == [7500, 15000]
    assert tuple(x % 10000 for x in pair) == (0, 1)
    print("Fibonacci zero indices", *zeros)
