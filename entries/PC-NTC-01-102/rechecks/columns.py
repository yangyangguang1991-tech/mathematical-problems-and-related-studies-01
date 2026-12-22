"""Column selections for the fixed-frequency estimate in Theorem B."""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import gcd


def selected(pattern):
    """Choose a label in each row, retaining distinct column numbers."""
    b = max(pattern)
    k = len(pattern)
    result = set()
    for labels in product(range(k), repeat=2*b):
        left = [i + pattern[labels[i]] for i in range(b)]
        right = [i + b - pattern[labels[i+b]] for i in range(b)]
        if len(set(left + right)) == 2*b:
            result.add(tuple(labels.count(j) for j in range(k)))
    return result


def signed(pattern):
    """Collect exact coefficients using row permutations and both sets of variables."""
    b = max(pattern)
    k = len(pattern)
    columns = range(2*b)
    coeff = Counter()
    choices = [tuple(j for j, x in enumerate(pattern) if x == d)
               for d in range(b+1)]
    for perm in permutations(columns):
        gaps = [perm[i]-i for i in range(b)] + [i-perm[i] for i in range(b, 2*b)]
        if not all(0 <= d <= b and choices[d] for d in gaps):
            continue
        sign = (-1)**sum(perm[i] > perm[j] for j in columns for i in range(j))
        for labels in product(*(choices[d] for d in gaps)):
            alpha = tuple(labels[:b].count(j) for j in range(k))
            beta = tuple(labels[b:].count(j) for j in range(k))
            coeff[alpha, beta] += sign
    groups = {}
    for (a, c), v in coeff.items():
        if v:
            key = tuple(x+y for x, y in zip(a, c))
            phase = tuple(x-y for x, y in zip(a, c))
            groups.setdefault(key, Counter())[phase] += v
    return groups


def signs(groups):
    """List a superset of the possible sign vectors, filling in any zeros."""
    symbols = {}
    rules = []
    for key in sorted(groups):
        terms = groups[key]
        fixed = terms.get((0, 0, 0, 0), 0)
        pairs = {}
        for w, v in terms.items():
            if not any(w):
                continue
            opposite = tuple(-x for x in w)
            assert terms[opposite] == v
            pairs[min(w, opposite)] = v
        if abs(fixed) > 2*sum(abs(v) for v in pairs.values()):
            rules.append((1 if fixed > 0 else -1, None))
        elif not fixed and len(pairs) == 1:
            w, v = next(iter(pairs.items()))
            rules.append((1 if v > 0 else -1, symbols.setdefault(w, len(symbols))))
        else:
            free = ("free", key)
            rules.append((1, symbols.setdefault(free, len(symbols))))
    for choice in product((-1, 1), repeat=len(symbols)):
        yield tuple(s if i is None else s*choice[i] for s, i in rules)


def arrangement(vectors):
    """Normalize real parts to (0, x, y, 1). Enumerate adjacent regions."""
    lines = set()
    for u, v in permutations(vectors, 2):
        a, b, c = [u[j]-v[j] for j in (1, 2, 3)]
        if a or b:
            g = gcd(a, b, c) * (1 if (a or b) > 0 else -1)
            lines.add((a//g, b//g, c//g))
    lines = sorted(lines)
    orders = set()
    regions = 1
    for i, (a, b, c) in enumerate(lines):
        # The line is (x, y) = (p, q) + t*(b, -a).
        p, q = (Fraction(-c, a), 0) if a else (0, Fraction(-c, b))
        cuts = set()
        earlier = set()
        for j, (e, f, g) in enumerate(lines):
            slope = e*b-f*a
            if not slope:
                continue
            t = -Fraction(e*p+f*q+g, slope)
            cuts.add(t)
            if j < i:
                earlier.add(t)
        regions += 1 + len(earlier)
        u = sorted(cuts)
        samples = [0] if not u else [u[0]-1] + [(s+t)/2 for s, t in zip(u, u[1:])] + [u[-1]+1]
        for t in samples:
            x, y = p+b*t, q-a*t
            den = x.denominator*y.denominator
            X, Y = int(x*den), int(y*den)
            for side in (-1, 1):
                keys = [(r*X+s*Y+w*den, side*(r*a+s*b)) for _, r, s, w in vectors]
                assert len(set(keys)) == len(keys)
                orders.add(tuple(sorted(range(len(keys)), key=keys.__getitem__)))
    assert len(orders) == regions
    return len(lines), orders


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for this computation.")
    expected = {
        "0001": (7, 11, 42, 6), "0011": (6, 10, 36, 5),
        "0012": (15, 41, 480, 13), "0112": (12, 28, 228, 11),
        "0013": (29, 104, 3010, 27), "0113": (22, 75, 1554, 20),
        "0123": (24, 85, 1948, 21), "0133": (30, 103, 2920, 27),
    }
    print("pattern vectors lines regions variations")
    for word, target in expected.items():
        pattern = tuple(map(int, word))
        vectors = sorted(selected(pattern))
        groups = signed(pattern)
        assert vectors == sorted(groups)
        assert all(sum(x*y for x, y in zip(w, pattern)) % 2 == 0 for w in vectors)
        lines, orders = arrangement(vectors)
        maximum = max(sum(signs_[i] != signs_[j] for i, j in zip(order, order[1:]))
                      for signs_ in signs(groups) for order in orders)
        result = (len(vectors), lines, len(orders), maximum)
        assert result == target, (word, result)
        print(word, *result)


if __name__ == "__main__":
    main()
