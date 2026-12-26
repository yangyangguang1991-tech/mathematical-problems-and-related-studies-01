#!/usr/bin/env python3
"""PT problem 14.2. Rational enclosures by the absolute-count-gap chain.

Standard library only.  Run with --self-test for finite, independently
enumerated examples.  A fixed horizon need not give a narrow interval.
"""
import sys
if not __debug__:
    raise RuntimeError("Keep assertions enabled.")
import argparse
import json
from collections import Counter, deque
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, isqrt

ZERO = (0, 0)


def floor_root(n, k):
    """Largest integer y with y**k <= n.  Exact for arbitrarily large n."""
    if n < 0 or k < 1:
        raise ValueError("root domain")
    if k == 1 or n < 2:
        return n
    if k == 2:
        return isqrt(n)
    a, b = 0, 1 << ((n.bit_length() + k - 1) // k)
    while b - a > 1:
        t = (a + b) // 2
        if t**k <= n:
            a = t
        else:
            b = t
    return a


def root_box(x, k, bits):
    """Dyadic bounds for x**(1/k), x a nonnegative rational."""
    x = F(x)
    a = x.numerator << (bits * k)
    b = x.denominator
    t = floor_root(a // b, k)
    return F(t, 1 << bits), F(t + int(t**k * b != a), 1 << bits)


def ceil_log2_int(n):
    if n < 1:
        raise ValueError("expected a positive integer")
    return (n - 1).bit_length()


def ceil_fraction(x):
    return -(-x.numerator // x.denominator)


def floor_log(n, base):
    if n < 1 or base < 2:
        raise ValueError("log domain")
    ans = 0
    while n >= base:
        n //= base
        ans += 1
    return ans


def vp(n, p):
    if n == 0:
        raise ValueError("zero has infinite valuation")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def factor_box(ell, bits):
    """Enclose ell/sqrt(pi*(ell-1)) by Machin and alternating series."""
    def arctan_inv(u):
        a, power = F(0), u
        for j in range(bits + 1):
            a += F((-1)**j, (2*j+1) * power)
            power *= u*u
        b = a + F((-1)**(bits+1), (2*bits+3) * power)
        return min(a, b), max(a, b)
    a, b = arctan_inv(5)
    c, d = arctan_inv(239)
    low, high = 16*a - 4*d, 16*b - 4*c
    assert 3 < low <= high < 4
    root_lo = root_box((ell-1)*low, 2, bits)[0]
    root_hi = root_box((ell-1)*high, 2, bits)[1]
    return ell / root_hi, ell / root_lo


def encode_integer(x):
    return str(x) if x.bit_length() < 12000 else hex(x)


def encode_fraction(x):
    x = F(x)
    if x.denominator == 1:
        return encode_integer(x.numerator)
    return encode_integer(x.numerator) + "/" + encode_integer(x.denominator)


def scaled_at_most(x, exponent, bound):
    """Compare x*2**exponent <= bound without materializing a huge exponent."""
    if x < 0 or exponent < 0 or bound < 0:
        raise ValueError("invalid scaled comparison")
    if x == 0:
        return True
    a = x.numerator * bound.denominator
    b = bound.numerator * x.denominator
    if a.bit_length() + exponent != b.bit_length():
        return a.bit_length() + exponent < b.bit_length()
    return (a << exponent) <= b


class System:
    def __init__(self, ell, m, residues=None):
        if min(ell, m) < 2 or gcd(ell, m) != 1 or m**(ell-1) >= ell**ell:
            raise ValueError("need coprime ell,m >= 2 and strictly negative drift")
        self.ell, self.m = ell, m
        self.r = tuple((-m*j) % ell for j in range(ell)) if residues is None else tuple(residues)
        if len(self.r) != ell or self.r[0] or any(
                (m*j + self.r[j]) % ell or m*j + self.r[j] <= 1 for j in range(1, ell)):
            raise ValueError("give exactly ell signed residues, including r_0 = 0")
        self.R = max(map(abs, self.r))
        self.C0 = F(self.R*(ell+1), ell**2-m)
        d = abs((ell-1)*self.r[1])
        for i in range(2, ell):
            d = gcd(d, self.r[i]-self.r[1])
        while gcd(d, ell*m) != 1:
            d //= gcd(d, ell*m)
        self.d = d
        self.step = lru_cache(maxsize=200000)(self._step)

    def _step(self, state, j):
        s, D = state
        ell, m, r = self.ell, self.m, self.r
        jj = (pow(m, s, ell)*j + D) % ell
        ss = s + int(jj != 0) - int(j != 0)
        if ss < 0:
            ss = 1
            num = r[j] - m*D
        else:
            num = (m if jj else 1)*D + r[jj] - m**ss*r[j]
        assert num % ell == 0
        return ss, num // ell

    def word(self, c):
        """Breadth-first search. Termination on the required states follows from (Ar)."""
        start = (0, c)
        todo, prev = deque([start]), {start: None}
        while todo:
            u = todo.popleft()
            for j in range(self.ell):
                v = self.step(u, j)
                if v in prev:
                    continue
                prev[v] = (u, j)
                if v == ZERO:
                    seq = []
                    while v != start:
                        v, a = prev[v]
                        seq.append(a)
                    seq.reverse()
                    check = start
                    for a in seq:
                        check = self.step(check, a)
                    assert check == ZERO
                    return seq
                todo.append(v)
        raise ValueError("a required state has no absorbing path")

    def constants(self):
        ell, m, R = self.ell, self.m, self.R
        # Only these finitely many small states undergo a search.
        h0 = int(self.C0)
        words = {str(c): self.word(c) for c in range(-h0, h0+1)
                 if c and c % self.d == 0}
        h_cert = max([1] + [len(x) for x in words.values()])
        # q=1/k. Both moment comparisons use rational upper enclosures.
        k, bits = 4, 18
        while True:
            def phi_upper(power):
                xs = [root_box(F(a, ell)**power, k, bits)[1] for a in (1, m)]
                return (xs[0]+(ell-1)*xs[1])/ell
            phi, phi2 = phi_upper(1), phi_upper(2)
            if max(phi, phi2) < 1:
                break
            k *= 2
            bits *= 2
        w = (1+phi)/2
        P = 2
        while ell % P:
            P += 1
        order = 1
        while pow(m, order, ell) != 1:
            order += 1
        y = m**order
        a_star = vp(y-1, P) + (vp(y+1, 2) if P == 2 else 0)
        Gw = 2*ell**2*((1+a_star)*w/(1-w)**2 + w*(1+w)/(1-w)**3)
        a = 1/(1-phi/w)
        B = root_box(F(2*R, ell), k, bits)[1]*(1+Gw)*a/w
        width_root = max(1, ceil_fraction(2*B))
        L = width_root**k
        assert 2*B <= width_root
        # From max size x, first divide by ell until free or <= C0.
        # One up step, at most floor(log_ell((mx+R)/ell)) frozen steps,
        # one down step. No enumeration of the integers through L.
        x, H, rounds = L, h_cert, 0
        while x > h0:
            v = max(1, (m*x+R)//ell)
            H += floor_log(x, ell) + 1 + floor_log(v, ell) + 1
            next_x = (m*x+R*(ell+1))//(ell*ell)
            assert 0 <= next_x < x
            x = next_x
            rounds += 1
        # 2*(H*ell**H + (a+B)/width_root) <= 2**K.
        K = 2 + max(ceil_log2_int(H) + H*ceil_log2_int(ell),
                    ceil_log2_int(ceil_fraction((a+B)/width_root)))
        return dict(k=k, w=w, phi=phi, phi2=phi2, a_star=a_star,
                    bits=bits, words=words, H=H, K=K, L=L, rounds=rounds,
                    C0=self.C0, d=self.d)

    def advance(self, states):
        nxt = Counter()
        for z, count in states.items():
            for j in range(self.ell):
                v = self.step(z, j)
                if v != ZERO:
                    nxt[v] += count
        return nxt

    def exact_raw(self, n, c):
        """Independent brute force, only for small test depths."""
        tot, gap, departures = 0, 0, 0
        for x in range(self.ell**n):
            a, b, h = x, x+c, 0
            for _ in range(n):
                j, jj = a % self.ell, b % self.ell
                a = ((self.m if j else 1)*a+self.r[j])//self.ell
                b = ((self.m if jj else 1)*b+self.r[jj])//self.ell
                new_h = h + int(jj != 0) - int(j != 0)
                departures += int(h == 0 and new_h != 0)
                h = new_h
            tot += int(h != 0 or a != b)
            gap += abs(h)
        return tot, gap, departures

def bounds(system, constants, n, states, total, target_bits=None):
    """The upper endpoint is base + coefficient * 2**K, returned unexpanded."""
    k, w, K = (constants[t] for t in ("k", "w", "K"))
    surviving, gap = sum(states.values()), sum(cnt*s for (s, D), cnt in states.items())
    f, lower = F(surviving, total), F(gap, total)
    upper_V = F(0)
    powers = {}
    for (s, D), cnt in states.items():
        if s not in powers:
            powers[s] = (system.m**s, w**s)
        ms, ws = powers[s]
        # Integer ceil root of |D|/m**s without evaluating fractional powers.
        z = (abs(D)+ms-1)//ms
        t = floor_root(z, k)
        t += int(t**k < z)
        assert (t == 0 and D == 0) or (t-1)**k * ms < abs(D) <= t**k * ms
        upper_V += cnt*ws*t
    upper_V /= total
    coeff = f + upper_V
    # pi precision grows with n. Even lower <= n would suffice.
    a, b = factor_box(system.ell, 20 + 2*(n+1).bit_length())
    lo, base, coef = a*lower, b*lower, b*coeff
    item = dict(n=n, surviving_words=encode_integer(surviving), states=len(states),
                total_words=encode_integer(total), f=encode_fraction(f),
                EM_lower=encode_fraction(lower), V_upper=encode_fraction(upper_V),
                EM_upper=dict(base=encode_fraction(lower), coefficient=encode_fraction(coeff), exponent=K),
                kappa_lower=encode_fraction(lo),
                kappa_upper=dict(base=encode_fraction(base), coefficient=encode_fraction(coef), exponent=K))
    if target_bits is not None:
        rem = F(1, 1 << target_bits) - (base-lo)
        item['target_bits'] = target_bits
        item['target_reached'] = rem >= 0 and scaled_at_most(coef, K, rem)
    return item


def enclose(ell, m, c, residues=None, n=10, target_bits=None, verify=False):
    """Use exactly n steps, or continue until width <= 2^(-target_bits)."""
    system = System(ell, m, residues)
    if c == 0 or c % system.d:
        raise ValueError("the question assumes a nonzero multiple of d_r")
    if (n is not None and n < 0) or (target_bits is not None and target_bits < 0):
        raise ValueError("negative depth or precision")
    if n is None and target_bits is None:
        raise ValueError("specify a horizon or precision")
    const = system.constants()
    state = Counter({(0, c): 1})
    t, total, previous_gap = 0, 1, 0
    while True:
        if verify:
            surv, gap, dep = system.exact_raw(t, c)
            assert surv == sum(state.values())
            assert gap == dep == sum(s*v for (s, d), v in state.items())
            assert gap >= ell * previous_gap
            previous_gap = gap
        if target_bits is not None or n == t:
            final = bounds(system, const, t, state, total, target_bits)
            if final.get('target_reached', False) or n == t:
                break
        state = system.advance(state)
        t += 1
        total *= ell
    return dict(ell=ell, m=m, c=c, residues=list(system.r),
                constants={{"K": "CN_exponent", "k": "q_denominator"}.get(k, k):
                           encode_fraction(x) if isinstance(x, F) else
                           encode_integer(x) if k == "L" else x for k, x in const.items()},
                result=final, raw_checked_through=t if verify else None)


def test_cases():
    assert floor_root(0, 7) == 0
    for k in (2, 3, 4, 7, 16):
        for y in range(90):
            a, b = root_box(F(y, 43), k, 11)
            assert a**k <= F(y, 43) <= b**k
    assert scaled_at_most(F(3, 4), 2, F(3))
    assert not scaled_at_most(F(1), 10**8, F(3))
    assert scaled_at_most(F(0), 10**8, F(0))
    cases = [(2, 3, 1, None, 11), (3, 2, -7, [0, 1, -1], 7),
             (3, 4, 5, [0, 5, 10], 7), (4, 5, -3, [0, -1, 6, -3], 6),
             (6, 5, 1, [0, 1, 2, 3, 4, -1], 5)]
    rows = [enclose(a, m, c, r, n, verify=True) for a, m, c, r, n in cases]
    assert rows[2]['constants']['d'] == 5
    try:
        enclose(3, 4, 1, [0, 5, 10], 2)
    except ValueError:
        pass
    else:
        raise AssertionError("illegal shift was accepted")
    # An independent test of the obstruction-index rescaling in PT 13.39.
    canonical = enclose(3, 4, 1, None, 7, verify=True)
    for key in ("surviving_words", "EM_lower"):
        assert canonical['result'][key] == rows[2]['result'][key]
    rows.append(canonical)
    return {"audit": "Checked every prefix depth from 0 through each listed horizon by independent integer enumeration. No numerical convergence claim.",
            "interval": "An upper endpoint object means base + coefficient * 2^exponent. Rational strings are exact.",
            "cases": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ell", type=int, default=3)
    parser.add_argument("--m", type=int, default=2)
    parser.add_argument("--c", type=int, default=1)
    parser.add_argument("--residues", type=int, nargs="+", help="r_0,...,r_{ell-1}, including 0")
    parser.add_argument("--steps", type=int, help="finite horizon or cap, defaults to 10 if no precision is set")
    parser.add_argument("--target-bits", type=int, help="stop when kappa width <= 2^(-bits), potentially prohibitive")
    parser.add_argument("--verify-small", action="store_true", help="also enumerate ell^n integer inputs")
    parser.add_argument("--self-test", action="store_true")
    opts = parser.parse_args()
    if opts.self_test or len(sys.argv)==1:
        output = test_cases()
    else:
        horizon = opts.steps if opts.steps is not None or opts.target_bits is not None else 10
        output = enclose(opts.ell, opts.m, opts.c, opts.residues, horizon, opts.target_bits, opts.verify_small)
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
