"""Direct matrix enumeration for the three finite lists in exact.md."""
from collections import Counter
from fractions import Fraction


def jumps(n):
    row = Counter()
    for a in range(1, n):
        d = n - a
        u = a * d - 1
        for c in range(1, u + 1):
            b, r = divmod(u, c)
            if r == 0:
                row[(a + b) // (c + d)] += 1
    return [m for m in sorted(row) if row[m] > row[m + 1] > 0]


def gap(n):
    j = jumps(n)
    return max((y - x for x, y in zip(j, j[1:])), default=0)


def check(ns, expected, ratio, solutions):
    vals = [gap(n) for n in ns]
    assert vals == expected, vals
    assert [n for n, k in zip(ns, vals) if Fraction(k, n) == ratio] == solutions
    print(ratio, list(ns), vals, solutions)


if __name__ == "__main__":
    check(range(15, 254, 30), [1, 6, 5, 13, 8, 20, 11, 15], Fraction(2, 15), [45])
    check(range(6, 23, 6), [1, 3, 4], Fraction(1, 6), [6])
    check(range(4, 39, 4), [1, 1, 3, 3, 3, 9, 5, 5, 13], Fraction(1, 4), [4, 12])
    assert jumps(45) == [0, 1, 2, 8]
