"""Rebuild two first-negative witnesses using only exact integer bounds."""
from fractions import Fraction
from math import comb, isqrt, prod
from pathlib import Path
import json


def primes_through(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            flags[p*p::p] = b"\0" * ((limit - p*p) // p + 1)
    return [p for p in range(2, limit + 1) if flags[p]]


def triangle(h):
    return h * (h + 1) // 2


def crt(residue, modulus, local_root, local_modulus):
    step = ((local_root - residue) * pow(modulus, -1, local_modulus)) % local_modulus
    return residue + step * modulus, modulus * local_modulus


def local_primes():
    # The two-block formula is closest to equality at t=1 in these examples.
    groups = [[5], [7], [17], [3]]
    ratio = Fraction(8, 7)
    for p in primes_through(20000):
        if p == 2 or p % 7 not in (1, 2, 4) or p in (3, 5, 17):
            continue
        groups[1].append(p)
        ratio *= Fraction(p + 1, p)
        if ratio > Fraction(201, 100):
            return groups
    raise ArithmeticError("prime range too short")


def make_n(residue_class, groups):
    # T_h = -3 mod 64 gives v_2(T_h+1)=1 and v_2(T_h+3)>=6.
    h = next(h for h in range(128) if triangle(h) % 64 == 61 and (h-2) % 4 == residue_class)
    modulus = 128
    for t, group in enumerate(groups):
        for p in group:
            root = next(x for x in range(p) if (x*x+x+2*t) % p == 0)
            h, modulus = crt(h, modulus, root, p)
    return h - 2


def pod_through(limit):
    counts = [1] + [0] * limit
    for part in range(1, limit + 1):
        if part % 4 != 2:
            for n in range(part, limit + 1):
                counts[n] += counts[n-part]
    return counts


def coefficient_sign(n, b, threshold):
    # Denote the odd part by m. Four times the coefficient equals
    # g*sigma(m) - lambda(n) - 4*b*threshold, where 0<=lambda(n)<=2*isqrt(m).
    odd = n
    v = 0
    while odd % 2 == 0:
        odd //= 2
        v += 1
    g = 1 if v == 0 else 2**(v+1) - 3
    cap = max(3000, 50 * odd.bit_length())
    residual = odd
    sigma_known = 1
    for p in primes_through(cap):
        if residual % p == 0:
            pe = 1
            while residual % p == 0:
                residual //= p
                pe *= p
            sigma_known *= (p*pe - 1) // (p-1)
    lower = g * sigma_known * residual - 2*isqrt(odd) - 4*b*threshold
    # All remaining primes exceed cap. There are at most bit_length distinct
    # ones. Bernoulli's inequality bounds their product of geometric factors.
    r = residual.bit_length() if residual > 1 else 0
    upper = g * sigma_known * residual * cap - 4*b*threshold * (cap-r)
    assert cap > r
    if lower > 0:
        return 1
    if upper < 0:
        return -1
    return 0


def build():
    groups = local_primes()
    pod = pod_through(4)
    assert pod == [1, 1, 1, 2, 3]
    data = {"odd_prime_groups_by_offset": groups, "cases": []}
    for a in (0, 3):
        N = make_n(a, groups)
        h = N + 2
        T = triangle(h)
        b = comb(2 + N//2, 2)
        assert N % 4 == a and all((T+t) % prod(ps) == 0 for t, ps in enumerate(groups))
        signs = [coefficient_sign(T+t, b, pod[t]) for t in range(len(pod))]
        assert signs == [1, 1, 1, 1, -1], (a, signs)
        data["cases"].append({"N_mod_4": a, "N": str(N), "digits_of_N": len(str(N)),
                              "coefficient_signs_from_T_to_T_plus_4": signs, "first_negative_offset": 4})
    return data


if __name__ == "__main__":
    result = build()
    path = Path(__file__).with_name("witnesses.json")
    if path.exists():
        assert result == json.loads(path.read_text(encoding="utf8"))
    print(json.dumps(result, indent=2))

