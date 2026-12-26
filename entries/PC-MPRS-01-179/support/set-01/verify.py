"""Integer certificates for the order-three modular equation and the real root.

Run with Python 3.8+ from any directory. No external package or network is used.
Laurent polynomials are {exponent: coefficient}. Retain all terms of every
finite product. Truncation occurs only when the initial j-series is made.
"""

from collections import defaultdict


def clean(p):
    return {n: a for n, a in p.items() if a}


def add(*terms):
    out = defaultdict(int)
    for p in terms:
        for n, a in p.items():
            out[n] += a
    return clean(out)


def scale(p, c):
    return clean({n: a * c for n, a in p.items()})


def sub(p, q):
    return add(p, scale(q, -1))


def mul(*terms):
    out = {0: 1}
    for p in terms:
        nxt = defaultdict(int)
        for m, a in out.items():
            for n, b in p.items():
                nxt[m + n] += a * b
        out = clean(nxt)
    return out


def shift(p, d):
    return {n + d: a for n, a in p.items()}


def j_coefficients(last):
    # Q*j = E4^3 * product (1-Q^n)^(-24), through degree last+1.
    stop = last + 1
    e4 = {0: 1}
    for d in range(1, stop + 1):
        for n in range(d, stop + 1, d):
            e4[n] = e4.get(n, 0) + 240 * d**3
    cube = mul(e4, e4, e4)
    coeff = [cube.get(n, 0) for n in range(stop + 1)]
    for n in range(1, stop + 1):
        for _ in range(24):
            for i in range(n, stop + 1):
                coeff[i] += coeff[i - n]
    return {n - 1: a for n, a in enumerate(coeff)}


def diagonal_certificate():
    j = j_coefficients(30)
    assert [j[i] for i in range(-1, 3)] == [1, 744, 196884, 21493760]
    j3 = {3 * n: a for n, a in j.items()}
    parts = [{n // 3: a for n, a in j.items() if n % 3 == r} for r in range(3)]
    u, v, w = parts
    b = sub(j, u)
    conjugate_product = add(mul(b, b, b), scale(shift(mul(v, v, v), 1), -1),
                            scale(shift(mul(w, w, w), 2), -1),
                            scale(shift(mul(b, v, w), 1), -3))
    diagonal = mul(sub(j, j3), conjugate_product)
    candidate = scale(mul(j, sub(j, {0: 54000}), sub(j, {0: 8000}),
                          sub(j, {0: 8000}), add(j, {0: 32768}),
                          add(j, {0: 32768})), -1)
    assert min(diagonal) == min(candidate) == -6
    coeff = [diagonal.get(n, 0) for n in range(-6, 1)]
    assert coeff == [candidate.get(n, 0) for n in range(-6, 1)]
    return coeff


def tribonacci_certificate():
    t = {1: 1}
    one = {0: 1}
    cubic = {3: 1, 2: -1, 1: -1, 0: -1}
    u = sub({8: 1}, one)
    remainder = sub(mul(u, u, u), {16: 128})
    while remainder and max(remainder) >= 3:
        k = max(remainder)
        remainder = sub(remainder, scale(shift(cubic, k - 3), remainder[k]))
    assert remainder == {}
    # Division-free independent identities for the two reductions in the paper.
    assert sub(sub({4: 1}, {3: 2}), {0: -1}) == mul(cubic, sub(t, one))
    assert sub(mul(add(t, one), add(t, one), add(t, one)), {4: 2}) == mul(cubic, {1: -2, 0: -1})


def weber_cubics():
    rows = [(11, 1, 1, 1, -1), (19, 0, -1, 3, 1), (43, 1, 0, 7, 3),
            (67, 1, -1, 13, 7), (163, 3, 2, 75, -17)]
    for d, lam, mu, a, b in rows:
        # Substitute T=F^3/2, and clear 8 before monic division by W(F).
        cubic = clean({3: 1, 2: -2 * lam, 1: 2 * mu, 0: -2})
        remainder = {9: 1, 6: -2 * a, 3: 4 * b, 0: -8}
        while remainder and max(remainder) >= 3:
            k = max(remainder)
            remainder = sub(remainder, scale(shift(cubic, k - 3), remainder[k]))
        assert not remainder, d
        assert all(t**3 - a * t**2 + b * t - 1 != 0 for t in (-1, 1)), d


if __name__ == "__main__":
    coeff = diagonal_certificate()
    tribonacci_certificate()
    weber_cubics()
    print("Phi_3(j,j), coefficients Q^-6,...,Q^0:", coeff)
    print("Diagonal factorization, cubic remainder and five minimal polynomials verified in Z.")
