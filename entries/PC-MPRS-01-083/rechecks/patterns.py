"""Pattern counts, equal-weight collisions and a finite tree example."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, lcm


def subsets(a):
    for mask in range(1 << len(a)):
        yield tuple(v for i, v in enumerate(a) if mask >> i & 1)


def avoid(b):
    return sum((Q((-1) ** len(s), lcm(*s)) for s in subsets(sorted(b))), Q())


def divisors(a, n):
    return tuple(b for b in a if n % b == 0)


def main():
    families = patterns = levels = collisions = 0
    for a in subsets(tuple(range(1, 10))):
        period = lcm(*a)
        rows = Counter(divisors(a, n) for n in range(1, period + 1))
        predicted, actual, kinds = Counter(), Counter(), Counter()
        for s in subsets(a):
            L = lcm(*s)
            if divisors(a, L) != s:
                assert rows[s] == 0
                continue
            B = {v // gcd(v, L) for v in a if L % v}
            prob = avoid(B) / L
            assert prob == Q(rows[s], period) > 0
            t = sum(1 + v % 3 for v in s)
            predicted[t] += prob
            kinds[t] += 1
            patterns += 1
        for n in range(1, period + 1):
            actual[sum(1 + v % 3 for v in a if n % v == 0)] += 1
        assert predicted == {t: Q(c, period) for t, c in actual.items()}
        assert sum(predicted.values()) == 1
        collisions += sum(m > 1 for m in kinds.values())
        levels += len(actual)
        families += 1
    assert families == 512 and patterns == 6624
    print("families", families, "realized patterns", patterns)
    print("levels", levels, "with multiple patterns", collisions)
    # A finite illustration of the extra weights, without asymptotic estimates.
    blocks = [(2, 3), (5, 7), (23, 29)]
    layer = {1}
    tree = set()
    B = set()
    for block, X in zip(blocks, [90, 900, 2400]):
        layer = {d * p for d in layer for p in block}
        tree.update(layer)
        new = {d for d in range(X // 2 + 1, X + 1) if d % 18 == 9
               and any(d % v == 0 for v in layer) and not divisors(B, d)}
        assert new
        B.update(new)
    assert not B & tree
    weights = {a: Q(1, 2**a) if a != 2 else Q(1) for a in tree}
    for b in B:
        weights[b] = 1 - sum(weights[a] for a in divisors(tree, b))
        assert weights[b] > 0
    for n in B | {2}:
        assert sum(weights[a] for a in divisors(weights, n)) == 1
    print("finite tree", len(tree), "extra generators", len(B),
          "checked values at level one", len(B) + 1)


if __name__ == "__main__":
    main()
