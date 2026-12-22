"""Recompute the exact polynomial and compare it with counts from partitions. Python 3.8+."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import sys


def trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def add(left, right, sign=1):
    total = left[:] + [0] * max(0, len(right) - len(left))
    for k, value in enumerate(right):
        total[k] += sign * value
    return trim(total)


def mul(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        if a:
            for j, b in enumerate(right):
                out[i + j] += a * b
    return trim(out)


def factors(degrees):
    out = [1]
    for d in degrees:
        out = add(out, [0] * d + out, -1)
    return out


def exact_quotient(num, den):
    """Polynomial division at the origin, with an exact multiplication check."""
    assert den[0] == 1 and len(num) >= len(den)
    degree = len(num) - len(den)
    rem = num[:]
    out = []
    for i in range(degree + 1):
        a = rem[i]
        out.append(a)
        for j, b in enumerate(den):
            rem[i + j] -= a * b
    assert not any(rem) and mul(out, den) == num
    return trim(out)


def certificate():
    h = factors([20, 20, 30, 30, 30, 30])
    exc = [0, 0, 0, 3, 0, 3, 0, 1, 0, 2, 0, 1, 0, 1]
    w = mul(h, exc)
    for j in (1, 2, 3):
        numerator = [0] * (3 * j + 1)
        numerator[0], numerator[j], numerator[3*j] = 2, -3, 1
        den = factors([3, 5] + [2*k for k in range(1, j+1) for _ in range(2)])
        term = [0] * (2*j*j) + mul(h, numerator)
        w = add(w, exact_quotient(term, den))
    w = add(w, exact_quotient([0]*7 + mul(exc, h), factors([2])), -1)
    w = add(w, exact_quotient([0]*16 + h, factors([1])), -1)
    assert len(w) == 179 and min(w) >= 0 and max(w) == 7837
    return w


def compare_counts(m, a, b, limit):
    """Weights, then multiplicity differences in ordinary unlabelled partitions with no ones."""
    rows = [Counter() for _ in range(limit + 1)]
    rows[0][0] = 1
    for part in range(2, limit + 1):
        weight = int(part % m == a % m) - int(part % m == b % m)
        for n in range(part, limit + 1):
            for difference, count in rows[n-part].items():
                rows[n][difference + weight] += count
    return [(sum(c for d, c in row.items() if d > 0),
             sum(c for d, c in row.items() if d < 0), row[0]) for row in rows]


def sum_expansion(limit):
    total = [0] * (limit + 1)
    j = 1
    while 2*j*j <= limit:
        term = [0] * (limit + 1)
        for shift, factor in [(0, 2), (j, -3), (3*j, 1)]:
            index = 2*j*j + shift
            if index <= limit:
                term[index] = factor
        for part in range(2, 2*j+1, 2):
            for _ in range(2):
                for n in range(part, limit + 1):
                    term[n] += term[n-part]
        total = [x + y for x, y in zip(total, term)]
        j += 1
    for part in range(3, limit + 1, 2):
        for n in range(part, limit + 1):
            total[n] += total[n-part]
    return total


def main():
    w = certificate()
    counts = compare_counts(2, 2, 1, 220)
    difference = [2*even - 3*odd for even, odd, tie in counts]
    assert difference == sum_expansion(220)
    assert difference[:16] == [0, 0, 2, -3, 4, -3, 3, -1, 4, 0, 2, 5, 3, 8, 3, 13]
    assert min(difference[10:]) > 0
    pairs = 0
    for m in range(2, 13):
        for a in range(1, m):
            for b in range(a+1, m+1):
                c, d = sorted([a if a > 1 else m + 1, b])
                rows = compare_counts(m, c, d, 48)
                delta = [low - high for low, high, _ in rows]
                if d - c >= 2:
                    assert min(delta) >= 0 and min(delta[c::m]) > 0
                else:
                    assert delta[c] == 1 and delta[d] == -1
                pairs += 1
    encoded = ','.join(map(str, w)).encode('ascii')
    report = {
        'H_factors': [20, 20, 30, 30, 30, 30],
        'coefficient_order': 'q^0 upwards',
        'W': w, 'degree': len(w) - 1, 'positive_coefficients': sum(c > 0 for c in w),
        'min': min(w), 'max': max(w), 'sum': sum(w),
        'coefficient_csv_sha256': hashlib.sha256(encoded).hexdigest(),
        'blocks_start_length_min_max': [[i, len(w[i:i+20]), min(w[i:i+20]), max(w[i:i+20])]
                                        for i in range(0, len(w), 20)],
        'counts_n_even_odd_tie': [[i, *counts[i]] for i in range(16)],
        'partition_definition_matches_generating_series_up_to': 220,
        'residue_pairs_tested': pairs, 'all_residue_weights_checked_through': 48,
    }
    target = Path(__file__).with_name('certificate.json')
    if sys.argv[1:] == ['--write']:
        target.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    else:
        assert not sys.argv[1:]
        assert report == json.loads(target.read_text(encoding='utf8'))
    print(json.dumps({k: v for k, v in report.items() if k not in ('W', 'counts_n_even_odd_tie')}))


if __name__ == '__main__':
    main()

