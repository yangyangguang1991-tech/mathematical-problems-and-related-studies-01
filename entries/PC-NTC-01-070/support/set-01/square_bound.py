"""Reproduce a finite, rigorous all-B irrationality bound for the square weighting.

All intervals are closed and scaled by the same power of two. The matrix
calculation uses only integers and exact fractions.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import comb


MAPS = [
    ((0, 10), (1,)),
    ((225,-600,-250,200,25), (-60,-8,20)),
    ((-1350,9900,-450,-6200,150,1100,50), (765,-102,-405,-4,51,10,5)),
    ((675,0,-350,0,75), (51,0,-22,0,3)),
    ((150,50), (11,5)),
    ((25,), (2,)),
]
BAD = ((1,1), (-1,1), (-11,5))


def translated(coeffs, start, direction):
    return [
        sum(c * comb(i, j) * start ** (i-j) * direction ** j
            for i, c in enumerate(coeffs) if i >= j)
        for j in range(len(coeffs))
    ]


def check_trap():
    """On each branch, denominator and numerator - 2*denominator have like sign."""
    checked = 0
    for start, direction in ((2,1), (-50,-1)):
        for i, (num, den) in enumerate(MAPS):
            if i == 0 and start < 0:
                # 10*(-50-t) is at most -50.
                checked += 1
                continue
            diff = [a-2*b for a,b in zip(
                (*num, *(0 for _ in range(len(den)-len(num)))),
                (*den, *(0 for _ in range(len(num)-len(den)))),
            )]
            q = translated(den, start, direction)
            d = translated(diff, start, direction)
            sign = 1 if q[0] > 0 else -1
            assert q[0]*sign > 0 and d[0]*sign > 0
            assert all(v*sign >= 0 for v in q+d)
            checked += 1
    return checked


def evaluate(coeffs, x, bits):
    """Enclose a polynomial on a rational interval using outward rounding."""
    lo, hi = x
    a = b = coeffs[-1] << bits
    for c in reversed(coeffs[:-1]):
        if a >= 0 and lo >= 0:
            lower, upper = a*lo, b*hi
        elif b <= 0 and hi <= 0:
            lower, upper = b*hi, a*lo
        elif a >= 0 and hi <= 0:
            lower, upper = b*lo, a*hi
        elif b <= 0 and lo >= 0:
            lower, upper = a*hi, b*lo
        else:
            vals = (a*lo, a*hi, b*lo, b*hi)
            lower, upper = min(vals), max(vals)
        a = (c << bits) + (lower >> bits)
        b = (c << bits) - ((-upper) >> bits)
    return a, b


def image_of(mapping, x, bits):
    num, den = mapping
    a, b = evaluate(num, x, bits)
    d, e = evaluate(den, x, bits)
    if e < 0:
        a,b,d,e = -b,-a,-e,-d
    assert d > 0, ('possible pole', x, num, den)
    return ((a << bits) // (e if a >= 0 else d),
            -((-b << bits) // (d if b >= 0 else e)))


def run(depth, bits):
    scale = 1 << bits
    zero = (0,0)
    todo = {zero}
    rows = []
    for step in range(1,depth+1):
        next_level = set()
        reached = 0
        for x in todo:
            for i, mapping in enumerate(MAPS):
                if x == zero and i == 0:
                    # Initial zero loops contribute no new words of length <= depth.
                    continue
                lo, hi = image_of(mapping, x, bits)
                assert lo <= hi
                assert all(hi * d < n * scale or lo * d > n * scale for n, d in BAD)
                if lo >= 2*scale or hi <= -50*scale:
                    reached += 1
                else:
                    next_level.add((lo, hi))
        todo = next_level
        checksum = sha256()
        for lo,hi in sorted(todo):
            checksum.update(f'{lo},{hi}\n'.encode())
        rows.append([step,len(todo),reached,checksum.hexdigest()])
    # For the last expansion to H we only need the parent X-values to avoid
    # BAD. These parents have index at most 10**(depth-1) and word length
    # at most depth, since X_1=R_1(0). Their children need not be tested.
    H = 10 ** depth
    # Nonzero Hankel indices persist when multiplied by any power of 10.
    rho = 1 + Fraction(10,H)
    bound = (1+rho)*rho**2
    return {
        'depth': depth, 'fraction_bits': bits, 'trap_checks': check_trap(),
        'certified_hankel_orders_through': str(H),
        'hankel_ratio_upper_bound': str(rho),
        'Rajchert_mu_upper_bound': str(1+rho),
        'BHWY_mu_upper_bound': str(bound),
        'excess_over_two': str(bound-2),
        'retained_and_absorbed_by_level': rows,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--depth', type=int, default=34)
    parser.add_argument('--bits', type=int, default=544)
    args = parser.parse_args()
    assert args.depth >= 3 and args.bits > 0
    print(json.dumps(run(args.depth,args.bits), indent=2))
