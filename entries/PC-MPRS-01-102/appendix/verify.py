"""Certify prescribed simple real zero counts with integer and dyadic arithmetic.

Run python verify.py --zeros N --terms k.  Five terms handle even N, and every
k >= 6 handles both parities. The two k >= 6 time functions do not depend on k.
"""

import argparse
from fractions import Fraction
from hashlib import sha256
import json
from math import isqrt


class PrecisionError(Exception):
    pass


def floor(q):
    return q.numerator // q.denominator


class Grid:
    def __init__(self, bits):
        self.bits = bits
        self.scale = 1 << bits

    def box(self, a, b=None):
        a = Fraction(a)
        b = a if b is None else Fraction(b)
        assert a <= b
        return Box(self, Fraction(floor(a * self.scale), self.scale),
                   Fraction(-floor(-b * self.scale), self.scale))

    def sqrt(self, x):
        assert x.lo >= 0

        def lower(v):
            return isqrt(floor(v * self.scale ** 2))
        return self.box(Fraction(lower(x.lo), self.scale),
                        Fraction(lower(x.hi) + 1, self.scale))

    def series(self, x, alternating):
        # arctan(x) or atanh(x), |x| <= 1/2. Horner evaluation and a
        # geometric bound on the omitted tail work with either sign of x.
        if max(abs(x.lo), abs(x.hi)) > Fraction(1, 2):
            raise PrecisionError("series argument")
        n = self.bits // 2 + 6
        ratio = x * x
        if alternating:
            ratio = -ratio
        acc = self.box(0)
        for j in reversed(range(n)):
            acc = Fraction(1, 2 * j + 1) + ratio * acc
        error = Fraction(2, 1 << (2 * n + 1))
        return x * acc + self.box(-error, error)

    def pi(self):
        return 16 * self.series(self.box(Fraction(1, 5)), True) - 4 * self.series(self.box(Fraction(1, 239)), True)

    def log(self, x):
        if x.hi < 1:
            return -self.log(1 / x)
        # Division by powers of two keeps the atanh argument small even for
        # the lower guard endpoints in the bisection calculations.
        if x.lo > 2:
            return 2 * self.series(self.box(Fraction(1, 3)), False) + self.log(x / 2)
        return 2 * self.series((x - 1) / (x + 1), False)

    def atan(self, x):
        y = x / (1 + self.sqrt(1 + x * x))
        return 2 * self.series(y, True)

    def angle(self, cosine, sine, pi):
        # cos and sin enclose the same angle in [0,pi]. This formula is
        # well conditioned even when the angle is close to 0 or pi.
        return pi / 2 - 2 * self.atan(cosine / (1 + sine))

    def isolate(self, func, left, right):
        left, right = Fraction(left), Fraction(right)
        sign = func(left)
        if not sign:
            return self.box(left)
        last = func(right)
        if not last:
            return self.box(right)
        assert (sign > 0) != (last > 0)
        while (right - left) * self.scale > 1:
            mid = (left + right) / 2
            value = func(mid)
            if not value:
                return self.box(mid)
            if (value > 0) == (sign > 0):
                left = mid
            else:
                right = mid
        return self.box(left, right)


class Box:
    def __init__(self, grid, lo, hi):
        self.grid, self.lo, self.hi = grid, lo, hi

    def other(self, x):
        return x if isinstance(x, Box) else self.grid.box(x)

    def __neg__(self):
        return Box(self.grid, -self.hi, -self.lo)

    def __add__(self, other):
        y = self.other(other)
        return Box(self.grid, self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-self.other(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = self.other(other)
        ends = [a * b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return self.grid.box(min(ends), max(ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = self.other(other)
        if y.lo <= 0 <= y.hi:
            raise PrecisionError("interval divisor contains zero")
        return self * self.grid.box(1 / y.hi, 1 / y.lo)

    def __rtruediv__(self, other):
        return self.other(other) / self

    def drop_floor(self):
        low, high = floor(self.lo), floor(self.hi)
        if low != high:
            raise PrecisionError("integer threshold")
        return low

    def ceil(self):
        return -(-self).drop_floor()


def envelope(u, kind):
    u2 = u * u
    inv = 1 / u2
    if kind == "even":
        return u - u2 - inv, u - 2 * u2 + 2 * inv
    cu = 4 * u * u2
    return cu - u2 - inv, 3 * cu - 2 * u2 + 2 * inv


def width(g, kind):
    if kind == "five":
        return g.log(1 + g.sqrt(g.box(2)))
    lo, mid, hi = (Fraction(1, 2), Fraction(1), Fraction(2)) if kind == "even" else (Fraction(1, 2), Fraction(3, 4), Fraction(1))
    left = g.isolate(lambda u: envelope(u, kind)[0] + 2, lo, mid)
    sign = 1 if kind == "even" else -1
    right = g.isolate(lambda u: envelope(u, kind)[0] + 2 * sign, mid, hi)
    return g.log(right) - g.log(left)


def phase_limits(g, kind, m, pi):
    if kind == "five":
        center = Fraction(3, 2) * g.log(g.box(2))
        slope = m / g.sqrt(g.box(1 + m * m))
        half = m * g.log(slope + g.sqrt(1 + slope * slope)) + g.atan(1 / g.sqrt(g.box(1 + 2 * m * m)))
        return m * center - half, m * center + half

    def critical(u):
        value, deriv = envelope(u, kind)
        return deriv * deriv + m * m * (value * value - 4)

    if kind == "even":
        left = g.isolate(critical, Fraction(1, 2), 1)
        right = g.isolate(critical, 1, 2)
        gl, dl = envelope(left, kind)
        gr, dr = envelope(right, kind)
        hl = g.angle(-gl / 2, dl / (2 * m), pi)
        hr = g.angle(-gr / 2, -dr / (2 * m), pi)
        return m * g.log(2 * left) - hl, m * g.log(2 * right) + hr

    # In the odd-family search K>=1 gives m>=6. At 3/4 the critical
    # polynomial is then negative, and each side has a unique zero.
    assert m >= 6 and critical(Fraction(3, 4)) < 0
    smaller = g.isolate(critical, Fraction(1, 2), Fraction(3, 4))
    larger = g.isolate(critical, Fraction(3, 4), 1)
    gl, dl = envelope(smaller, kind)
    gr, dr = envelope(larger, kind)
    wl = g.angle(-gl / 2, dl / (2 * m), pi)
    wr = g.angle(-gr / 2, dr / (2 * m), pi)
    return m * g.log(2 * smaller) - wl, m * g.log(2 * larger) - wr


def search(k, target):
    if k < 5 or (k == 5 and target % 2) or target < 0:
        raise ValueError("requires k>=6, or k=5 with a nonnegative even target")
    pairs, odd = divmod(target, 2)
    kind = "five" if k == 5 else ("odd" if odd else "even")
    if not pairs:
        return {"family": kind, "terms": k, "zeros": target, "frequency": 1,
                "candidate_range": [1, 1], "lattice_count": 0, "base_case": True}
    bits = max(48, pairs.bit_length() + 25)
    while True:
        try:
            g = Grid(bits)
            pi = g.pi()
            step = pi / width(g, kind)
            if kind == "five":
                start, end = (pairs - 1) * step, pairs * step
            elif kind == "even":
                start, end = (2 * pairs - 1) * step, 2 * pairs * step
            else:
                start, end = 2 * pairs * step, (2 * pairs + 1) * step
            first, last = max(1, start.drop_floor()), end.ceil()
            assert last - first + 1 <= (9 if odd else 6)
            for m in range(first, last + 1):
                low, high = phase_limits(g, kind, m, pi)
                # Count (2j+1)pi strictly between the limiting phases.
                jl, jr = (low / pi - 1) / 2, (high / pi - 1) / 2
                a, b = jl.drop_floor() + 1, jr.drop_floor()
                if not (a - 1 < jl.lo <= jl.hi < a and b < jr.lo <= jr.hi < b + 1):
                    raise PrecisionError("strict lattice separation")
                if b - a + 1 == pairs:
                    return {"family": kind, "terms": k, "zeros": target, "frequency": m,
                            "candidate_range": [first, last], "dyadic_bits": bits,
                            "first_lattice_index": a, "last_lattice_index": b,
                            "lattice_count": b - a + 1}
            raise AssertionError("No frequency in the proved bracket")
        except PrecisionError:
            bits *= 2


def product(p, q):
    out = {}
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            key = (a + c, b + d)
            out[key] = out.get(key, 0) + x * y
    return {key: value for key, value in out.items() if value}


def coefficient_table(k, kind):
    if kind == "five":
        p = {(1, 1): Fraction(1, 2), (-1, 1): 4, (0, 0): -2}
        q = {(0, 2): 2, (1, 1): Fraction(1, 2), (-1, 1): 4, (0, 0): 2}
        table = {key: 4 * c for key, c in product(p, q).items()}
        assert table == {(2, 2): 1, (-2, 2): 64, (1, 3): 4, (-1, 3): 32, (0, 0): -16}
    else:
        d = k - 4
        H = {(2 * j, j): 1 for j in range(d)}
        p, C = (1, 1) if kind == "even" else (3, 4)
        G = {(0, 0): 1, (0, 2): 1, (2, 1): -1, (-2, 1): -1, (p, 1): C}
        raw = product(H, G)
        closed = {(0, 0): 1, (-2, 1): -1, (2 * d, d): -1, (2 * d - 2, d + 1): 1}
        closed.update({(p + 2 * j, j + 1): C for j in range(d)})
        assert raw == closed
        table = {(a, b): c * (-1) ** b * Fraction(2) ** (2 * d - a) for (a, b), c in raw.items()}
        assert [table[p + 2 * j, j + 1] for j in range(d)] == [
            (-1) ** (j + 1) * 2 ** (2 * d - 1 - 2 * j) for j in range(d)]
    assert len(table) == len({a for a, b in table}) == k
    assert all(Fraction(v).denominator == 1 and v for v in table.values())
    return [[a, b, int(table[a, b])] for a, b in sorted(table)]


def certificate(terms, zeros):
    result = search(terms, zeros)
    table = coefficient_table(terms, result["family"])
    result["coefficient_table_sha256"] = sha256(json.dumps(table, separators=(",", ":")).encode("ascii")).hexdigest()
    result["coefficient_table"] = table
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terms", type=int)
    parser.add_argument("--zeros", type=int)
    args = parser.parse_args()
    if (args.terms is None) != (args.zeros is None):
        parser.error("supply --terms and --zeros together")
    cases = [(args.terms, args.zeros)] if args.terms is not None else [
        (5, 0), (5, 2), (5, 2 * 10 ** 120), (6, 0), (6, 1), (6, 2), (6, 3),
        (6, 2 * 10 ** 120), (6, 2 * 10 ** 120 + 1), (31, 1555), (32, 1554)]
    print(json.dumps([certificate(k, n) for k, n in cases], indent=2))


if __name__ == "__main__":
    main()
