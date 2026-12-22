"""Rational enclosures for Conjecture 2.3 of Flórez–Ramírez–Villamizar.

All endpoints have denominator 10**75. Every division rounds outwards.
Python >=3.9, standard library only. No input data or network access.
"""
from dataclasses import dataclass
import json

S = 10**75
N = 760
J = 175


def ceildiv(a, b):
    return -((-a)//b)


@dataclass(frozen=True)
class I:
    lo: int
    hi: int

    def __add__(self, other):
        return I(self.lo+other.lo, self.hi+other.hi)

    def __mul__(self, other):
        assert self.lo >= 0 and other.lo >= 0
        return I(self.lo*other.lo//S, ceildiv(self.hi*other.hi, S))

    def __truediv__(self, other):
        assert self.lo >= 0 and other.lo > 0
        return I(self.lo*S//other.hi, ceildiv(self.hi*S, other.lo))

    def complement(self):
        assert self.hi < S
        return I(S-self.hi, S-self.lo)


def power(a, n):
    out = I(S, S)
    while n:
        if n % 2:
            out = out*a
        n //= 2
        if n:
            a = a*a
    return out


def polynomial(c, x):
    low = high = 0
    for k in reversed(c):
        low = k*S + low*x.lo//S
        high = k*S + ceildiv(high*x.hi,S)
    return I(low, high)


def u_prefix():
    """U_j(z)=U(z^j,z), by deleting the bottom row of a stack."""
    u = [0]*(N+1)
    keep = {}
    for j in range(N-1, 0, -1):
        t = j+1
        for _ in range(2):
            for n in range(t, N+1):
                u[n] += u[n-t]
        for n in range(t, N+1, t):
            u[n] += 1
        if j <= J+1:
            keep[j] = u.copy()
    return keep


def decimal_at(k, places, up):
    unit = 10**(75-places)
    z = ceildiv(k,unit) if up else k//unit
    whole, part = divmod(z,10**places)
    return str(whole)+"."+str(part).zfill(places)


def interval_strings(a, places=33):
    return [decimal_at(a.lo,places,False),decimal_at(a.hi,places,True)]


def certify():
    u = u_prefix()
    e, cumulative = [], 0
    for k in u[1]:
        e.append(cumulative)
        cumulative += k
    de = [k*e[k] for k in range(1,N+1)]
    small = ceildiv(S*17**(N+1),20**(N+1))
    e_tail = I(0, 14*small)
    u_tail = I(0, 9*small)
    de_tail = I(0, 28*(N+1)*small)
    def evaluate_e(k):
        return polynomial(e, I(k,k)) + e_tail
    lo, hi = S//2, 51*S//100
    assert evaluate_e(lo).hi < S < evaluate_e(hi).lo
    while hi-lo > 10**34:
        mid = (hi+lo)//2
        probe = evaluate_e(mid)
        if probe.hi < S:
            lo = mid
        elif probe.lo > S:
            hi = mid
        else:
            # The nonnegative coefficients include e_3>=1 and e_4>=2.
            # Hence E'(x)>1 on this entire interval.
            assert e[3] >= 1 and e[4] >= 2
            radius = max(S-probe.lo,probe.hi-S)+2
            lo, hi = max(lo,mid-radius), min(hi,mid+radius)
            break
    assert evaluate_e(lo).hi < S < evaluate_e(hi).lo
    rho = I(lo,hi)
    slope = polynomial(de,rho) + de_tail
    # All compositions bound the unknown residual G_{J+1}.
    atom = power(rho,J+2)/rho.complement()
    g = I(0, (atom/atom.complement()).hi)
    for j in range(J,0,-1):
        t = power(rho,j+1)
        a = t/t.complement()
        next_u = polynomial(u[j+1],rho)+u_tail
        g = a + g/(t.complement()*t.complement()*(a*next_u).complement())
    rate = I(S,S)/rho
    prefactor = g/(rho*rho.complement()*rho.complement()*slope)
    assert all(x.hi-x.lo < 10**(75-34) for x in (rho,rate,prefactor))
    return {"truncation_degree":N, "last_shift":J, "integer_scale_digits":75,
            "rho":interval_strings(rho), "growth":interval_strings(rate),
            "prefactor":interval_strings(prefactor), "enclosed_decimal_places":33,
            "E_prime_at_rho":interval_strings(slope,28),
            "G_1_at_rho":interval_strings(g,28),
            "tail_majorant_radius":"3/5", "argument_upper_bound":"51/100"}


if __name__=="__main__":
    print(json.dumps(certify(), indent=2))
