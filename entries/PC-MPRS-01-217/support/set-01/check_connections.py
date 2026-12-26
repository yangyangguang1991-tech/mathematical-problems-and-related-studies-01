"""Integer checks of the adjacent-coefficient identity and a rational enclosure of A388471."""
from fractions import Fraction
from pathlib import Path


def compare_prefix(identifier, values):
    """Compare locally computed terms against a fingerprint of an OEIS prefix."""
    import hashlib
    import json
    p = Path(__file__).with_name("prefixes.json")
    row = json.loads(p.read_text(encoding="utf-8"))[identifier]
    n = row["count"]
    assert 0 < n <= len(values)
    raw = ",".join(map(str, values[:n])).encode("ascii")
    assert hashlib.sha256(raw).hexdigest() == row["digest"]


def part_counts(max_odd, limit):
    a = [1] + [0]*limit
    for odd in range(1, max_odd+1, 2):
        for n in range(odd, limit+1):
            a[n] += a[n-odd]
    return a


def mock_theta(limit):
    result = [0]*(limit+1)
    h = [0]*(limit+2)
    k = 0
    while k*(k+1) <= limit+1:
        shift = k*(k+1)
        counts = part_counts(2*k+1, limit+1-shift)
        smaller = part_counts(2*k-1, limit+1-shift)
        for n in range(limit+2-shift):
            h[shift+n] += smaller[n]
            if shift+n <= limit:
                result[shift+n] += counts[n]
            # At fixed k, the coefficient of b_k-a_k equals that of a_{k+1}/q.
            check = counts[n-2*k-1] if n >= 2*k+1 else 0
            assert counts[n]-smaller[n] == check
        k += 1
    assert result == [h[n]+h[n+1] for n in range(limit+1)]
    for values, identifier in ((h, "A376628"), (result, "A067357"),
                               ([(-1)**n*c for n,c in enumerate(result)], "A053254")):
        compare_prefix(identifier, values)
    for t in (-2, 1, 3):
        first = [0]*(limit+1)
        second = [1]+[0]*limit
        p = [1]+[0]*limit
        for k in range(limit+1):
            degree = k*(k+1)
            if degree <= limit:
                c = part_counts(2*k-1, limit-degree)
                for j, val in enumerate(c):
                    first[j+degree] += t**k*val
            for n in range(limit-k-1):
                second[n+k+2] += t*p[n]
            odd = 2*k+3
            for n in range(limit, odd-1, -1):
                p[n] += t*p[n-odd]
        assert first == second
    return result


def omega(limit):
    # Compare Fine's series, the defining double denominator, and Bala's first difference.
    first, double, diff = ([0]*(limit+1) for _ in range(3))
    diff[0] = 1
    counts, pairs = [1]+[0]*limit, [1]+[0]*limit
    for k in range(limit+1):
        odd = 2*k+1
        for n in range(odd, limit+1):
            counts[n] += counts[n-odd]
        weight = 2*k*(k+1)
        if weight <= limit:
            for _ in range(2):
                for n in range(odd, limit+1):
                    pairs[n] += pairs[n-odd]
            for n in range(limit-weight+1):
                double[weight+n] += pairs[n]
        for n in range(limit-k+1):
            first[k+n] += counts[n]
        for n in range(limit-3*k):
            diff[3*k+1+n] += counts[n]
    assert first == double
    assert diff == [first[0]]+[first[n]-first[n-1] for n in range(1, limit+1)]
    compare_prefix("A053253", first)


def ceil_ratio(a, b):
    return -(-a//b)


def atan_inverse(d, terms):
    # Alternating partial sums bracket atan(1/d).
    v = sum((Fraction((-1)**k, (2*k+1)*d**(2*k+1)) for k in range(terms)), Fraction())
    w = v + Fraction((-1)**terms, (2*terms+1)*d**(2*terms+1))
    return min(v, w), max(v, w)


def nome(scale):
    a, b = atan_inverse(5, 90)
    c, d = atan_inverse(239, 36)
    # Machin's formula, with endpoints rounded outward in units of 1/scale.
    lo, hi = (16*a-4*d)*scale, (16*b-4*c)*scale
    lo, hi = lo.numerator//lo.denominator, ceil_ratio(hi.numerator, hi.denominator)
    assert 3*scale < lo < hi < 4*scale
    term_lo = term_hi = low = high = scale
    for k in range(1, 130):
        term_lo = term_lo*lo//(4*scale*k)
        term_hi = ceil_ratio(term_hi*hi, 4*scale*k)
        if k % 2:
            even_upper = high
            low, high = low-term_hi, high-term_lo
        else:
            low, high = low+term_lo, high+term_hi
    # Last odd partial sum gives the lower bound, previous even sum the upper.
    low, high = low, even_upper
    for _ in range(2):
        low, high = low**2//scale, ceil_ratio(high**2, scale)
    assert 0 < low < high < scale//20
    return low, high


def check_constant():
    limit = 110
    distinct = [1]+[0]*limit
    for k in range(1, limit+1):
        for i in range(limit, k-1, -1):
            distinct[i] += distinct[i-k]
    triangles = [k*(k+1)//2 for k in range(limit+1) if k*(k+1)//2 <= limit]
    g = [sum(distinct[n-j] for j in triangles if j <= n) for n in range(limit+1)]
    assert mock_theta(2*limit)[::2] == g
    compare_prefix("A085140", g)
    omega(2*limit)
    scale = 10**106
    x, y = nome(scale)
    low = high = 0
    for coefficient in reversed(g):
        low = coefficient*scale + low*x//scale
        high = coefficient*scale + ceil_ratio(high*y, scale)
    # G(1/2) <= 1/E(1/2)^2 <= 16, using product(1-x_i) >= 1-sum(x_i)
    # on factors with i>=2. Thus the omitted tail is <16*(1/10)^(limit+1).
    high += ceil_ratio(16*scale, 10**(limit+1))
    place = 10**86
    assert low*place//scale == high*place//scale
    digits = str(low*place//scale)
    assert len(digits) == 87
    compare_prefix("A388471", list(map(int, digits)))
    print(f"Verified the mock-theta identities through degree {2*limit} "
          f"and all {len(digits)} recorded digits of A388471 by rational bounds.")


if __name__ == "__main__":
    check_constant()
