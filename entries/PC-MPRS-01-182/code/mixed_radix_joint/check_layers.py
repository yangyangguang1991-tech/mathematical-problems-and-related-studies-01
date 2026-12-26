"""Check the mixed-radix formula by explicit factor and residue enumeration."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, lcm
from random import Random
import json

from check_roots import echelon, gram, order, root_powers, roots


def field_rows(rows, M):
    """Expand an arbitrary cyclotomic matrix as a rational linear map."""
    powers = root_powers(M)
    phi = len(powers[0])
    expanded = []
    for row in rows:
        block = [[] for _ in range(phi)]
        for entries in row:
            for s in range(phi):
                image = [sum(powers[(exp+s) % M][a] for exp in entries)
                         for a in range(phi)]
                for a in range(phi):
                    block[a].append(image[a])
        expanded.extend(block)
    return echelon(expanded)


def check(q, points):
    M = lcm(*(phase.denominator for _, phase, _, _ in points))
    L = lcm(order(q, M), *(e for _, _, e, _ in points))
    D = q**L
    assert all(m > 0 and m % q and gcd(q, t.denominator) == 1
               and 0 <= r < e for m, t, e, r in points)
    masks = [set(range(r, L, e)) for m, t, e, r in points]
    product, residues, layer, distinct = [], [], [], set()
    for (m, t, e, r), mask in zip(points, masks):
        counts, poles, indexed = Counter(), Counter(), Counter()
        for k in mask:
            indexed.update((k, angle) for angle in roots(m, t))
            scale = q**k
            for angle in roots(m*scale, t*scale % 1):
                assert angle.denominator % D
                counts[angle] += 1
                poles[angle] += Q(1, scale)
        product.append(counts)
        residues.append(poles)
        layer.append(indexed)
        distinct.update(counts)
    C, F = [], []
    for i, (m, t, e, r) in enumerate(points):
        c_row, f_row = [], []
        for j, (n, u, b, a) in enumerate(points):
            g = gcd(m, n)
            overlap = L // lcm(e, b) if (r-a) % gcd(e, b) == 0 else 0
            c_row.append(g * overlap if (t*(n//g) - u*(m//g)).denominator == 1 else 0)
            f_row.append([int((u-t)*M)*pow(q, k, M) % M
                          for k in masks[i] & masks[j]] if m == n else [])
        C.append(c_row)
        F.append(f_row)
    assert C == gram(layer)
    cspace = echelon(C)
    assert cspace == echelon(gram(product)) == echelon(gram(residues))
    A = []
    for m in sorted({p[0] for p in points}):
        for k in range(L):
            A.append([[int(t*M)*pow(q, k, M) % M] if m == n and k in masks[i] else []
                      for i, (n, t, e, r) in enumerate(points)])
    aspace = field_rows(A, M)
    assert aspace == field_rows(F, M)
    phi = len(root_powers(M)[0])
    assert len(aspace) % phi == 0
    rf, rv = len(aspace) // phi, len(cspace)
    assert rf <= rv
    return rf, rv, L, len(distinct)


def cases():
    rng = Random(918246)
    for q in [2, 3, 5, 6, 7, 10, 12]:
        for M in [1, 2, 3, 4, 5, 7]:
            if gcd(q, M) > 1:
                continue
            for es in [[1], [1, 2], [1, 3], [2, 3], [2, 4]]:
                if q**(lcm(order(q, M), *es)-1) > 110:
                    continue
                ms = [m for m in range(1, 7) if m % q]
                points = []
                for j in range(5):
                    e = rng.choice(es)
                    points.append((rng.choice(ms), Q(rng.randrange(M), M), e, rng.randrange(e)))
                yield q, points
                # Include a dependence in addition to independently drawn rows.
                yield q, points[:4] + [points[0]]
    for q in [2, 3, 6, 10, 12]:
        yield q, [(1, Q(0), 1, 0), (1, Q(0), 2, 0), (1, Q(0), 2, 1)]
    yield 2, [(1,Q(0),1,0),(1,Q(0),2,1),(1,Q(1,3),2,0),
              (1,Q(2,3),2,0),(3,Q(0),2,0)]
    yield 6, [(2,Q(1,7),1,0),(2,Q(1,7),2,0),(2,Q(1,7),2,1),(3,Q(0),2,0)]
    # Non-nested congruence classes mod 2 and 3.
    yield 2, [(1,Q(0),2,1),(1,Q(0),3,2),(1,Q(0),6,5),(1,Q(0),1,0)]


def main():
    count = columns = strict = mixed = maximum = maxperiod = 0
    bases = set()
    for q, pts in cases():
        rf, rv, L, size = check(q, pts)
        count += 1
        columns += len(pts)
        strict += rf < rv
        mixed += len({p[2] for p in pts}) > 1
        maxperiod = max(maxperiod, L)
        maximum = max(maximum, size)
        bases.add(q)
    special = [(1,Q(0),1,0),(1,Q(0),2,1),(1,Q(1,3),2,0),
               (1,Q(2,3),2,0),(3,Q(0),2,0)]
    assert check(2, special)[:2] == (3,4)
    return dict(cases=count, normalized_columns=columns, distinct_exponents_cases=mixed,
                strict_f_vs_v=strict, largest_period=maxperiod, max_distinct_roots=maximum,
                primitive_radices=sorted(bases), five_pair_example=[3,4,4],
                arithmetic="rational and cyclotomic, exact")


if __name__ == "__main__":
    print(json.dumps(main(), sort_keys=True, indent=2))
