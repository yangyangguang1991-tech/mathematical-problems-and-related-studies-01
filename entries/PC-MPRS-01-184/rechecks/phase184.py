"""Compare the graph formula with independent elimination over Q."""
from fractions import Fraction as Q


def rank(vectors):
    basis = {}
    for row in vectors:
        r = list(map(Q, row))
        for j in sorted(basis):
            if r[j]:
                r = [a - r[j] * b for a, b in zip(r, basis[j])]
        if any(r):
            j = next(i for i, x in enumerate(r) if x)
            basis[j] = [x / r[j] for x in r]
    return len(basis)


def graph(d, m, a, chosen):
    if m % d:
        return len(chosen)
    inside = set(range(0, m, d))
    mark = set()
    nbr = {i: set() for i in inside}
    successor = {}
    for w in set(range(m)) - chosen:
        v = (w * d) % m
        if w in inside:
            nbr[w].add(v)
            nbr[v].add(w)
            successor[w] = v
        else:
            mark.add(v)
    free = 0
    unseen = inside.copy()
    while unseen:
        comp = set()
        stack = [min(unseen)]
        while stack:
            i = stack.pop()
            if i in comp:
                continue
            comp.add(i)
            stack.extend(nbr[i])
        unseen -= comp
        if mark & comp:
            continue
        i = min(comp)
        seen = {}
        while i in successor and i not in seen:
            seen[i] = len(seen)
            i = successor[i]
        if i not in seen or Q(a, d) ** (len(seen) - seen[i]) == 1:
            free += 1
    return len(chosen) - free


def compare(d, m):
    tests = 0
    for a in (1, -d, d, d + 1):
        vectors = [[d * (j == i) - a * (j * d % m == i)
                    for j in range(m)] for i in range(0, m, d) if m % d == 0]
        assert rank(vectors) == len(vectors)
        for mask in range(1 << m):
            chosen = {j for j in range(m) if mask >> j & 1}
            omitted = [[x for i, x in enumerate(v) if i not in chosen]
                       for v in vectors]
            expected = len(chosen) - len(vectors) + rank(omitted)
            assert graph(d, m, a, chosen) == expected
            tests += 1
    return tests


if __name__ == "__main__":
    assert [graph(2, 6, a, {1, 3, 5}) for a in (-2, 1, 2, 3)] == [2, 3, 1, 3]
    print("subset comparisons", sum(compare(d, m) for d in range(2, 6)
                                    for m in range(1, 10)))
    count = 0
    for n in range(1, 1001):
        for a in (-3, -2, 0, 1, 2, 5):
            p, q, t, k = 0, 0, n, 0
            while True:
                p -= a ** k
                q += a ** k * (-1) ** (t - 1)
                if t % 2:
                    break
                t //= 2
                k += 1
            assert (2 - a) * p - a * q == -2
            count += 1
    print("binary coefficients", count)
