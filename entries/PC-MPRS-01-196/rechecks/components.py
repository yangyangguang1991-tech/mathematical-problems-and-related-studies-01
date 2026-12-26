"""Exact CRT test of the one-prime-power-and-arbitrary-complement gap criterion."""
from bisect import bisect_right
from fractions import Fraction
from math import gcd
import json


def prime_powers(number):
    factors = []
    remaining = number
    p = 2
    while p * p <= remaining:
        exponent = 0
        while remaining % p == 0:
            exponent += 1
            remaining //= p
        if exponent:
            factors.append((p, exponent, p**exponent))
        p += 1
    if remaining > 1:
        factors.append((remaining, 1, remaining))
    return factors


def trace_roots(modulus, a):
    if modulus == 1:
        return {0: [0]}
    traces = {}
    for x in range(1, modulus):
        if gcd(x, modulus) == 1:
            s = (x + a * pow(x, -1, modulus)) % modulus
            traces.setdefault(s, []).append(x)
    return traces


def valuation_up_to(value, p, e):
    result = 0
    while result < e and value % p == 0:
        value //= p
        result += 1
    return result


def squared_gap_sum(points, modulus):
    previous = points[-1] - modulus
    total = 0
    for x in points:
        total += (x-previous)**2
        previous = x
    return total


def check(q, a):
    actual = {}
    for x in range(1, q):
        if gcd(x, q) != 1:
            continue
        y = (a * pow(x, -1, q)) % q
        actual.setdefault((x+y) % q, set()).add(x+y)
    full_count = len(actual)
    full_single = sum(len(sums) == 1 for sums in actual.values())
    results = []
    for p, e, n in prime_powers(q):
        complement = q // n
        mu = pow(n, -1, complement) if complement != 1 else 0
        b = pow(complement, -1, n)
        local = trace_roots(n, a)
        other = trace_roots(complement, a)
        assert full_count == len(local) * len(other)
        checked = 0
        saturations = 0
        single = 0
        forecast = Fraction(0)
        pattern_cache = {}
        for local_trace, roots in local.items():
            x = roots[0]
            y = (local_trace - x) % n
            v = valuation_up_to(x-y, p, e)
            if 2*v >= e:
                saturations += 1
                assert len(roots) == p**(e//2)
                assert len({z % p**((e+1)//2) for z in roots}) == 1
                continue
            g = p**v
            step = n//g
            assert len(roots) == 2*g
            assert {z % step for z in roots} == {x % step, y % step}
            U = b*x*complement % q
            A = -U % q
            for residual_trace, residual_roots in other.items():
                key = (g, residual_trace)
                if key not in pattern_cache:
                    offsets = sorted({(mu*z*n+j*(q//g)) % q
                                      for z in residual_roots for j in range(g)})
                    downstairs = sorted({g*mu*z % complement for z in residual_roots})
                    gap_square = Fraction(squared_gap_sum(downstairs, complement),
                                          g*complement**2)
                    assert gap_square == Fraction(squared_gap_sum(offsets, q), q**2)
                    pattern_cache[key] = offsets, gap_square
                offsets, gap_square = pattern_cache[key]
                h = (b*local_trace*complement+mu*residual_trace*n) % q
                B = (h-U) % q
                assert A not in offsets and B not in offsets
                gap_a = bisect_right(offsets, A) % len(offsets)
                gap_b = bisect_right(offsets, B) % len(offsets)
                is_single = gap_a == gap_b
                assert is_single == (len(actual[h]) == 1)
                forecast += gap_square
                checked += 1
                single += is_single
        assert saturations <= 4
        assert checked + saturations*len(other) == full_count
        results.append({"prime_power": n, "checked_fibers": checked,
                        "saturated_local_traces": saturations,
                        "nonsaturated_single_fibers": single,
                        "actual_D_over_B": str(Fraction(full_single, full_count)),
                        "gap_prediction_saturated_assigned_zero": str(forecast/full_count)})
    return results


def main():
    work = [(q, a) for q in range(2, 151) for a in range(1, q) if gcd(a, q) == 1]
    extra_moduli = [96, 108, 120, 125, 128, 162, 225, 256, 288,
                    343, 420, 512, 625, 729, 1152, 1225, 1728, 2401]
    work.extend((q, a) for q in extra_moduli for a in (1, 5, 7, 17, 19) if gcd(a,q) == 1)
    component_count = checked = 0
    max_sat = 0
    examples = {}
    for q, a in work:
        parts = check(q, a)
        component_count += len(parts)
        checked += sum(item["checked_fibers"] for item in parts)
        max_sat = max(max_sat, max(item["saturated_local_traces"] for item in parts))
        if q in (120, 512, 1225, 2401) and a == 1:
            examples[str(q)] = parts
    return {"case_scope": "all units and all full prime-power components at q=2..150 plus stated extensions",
            "extra_moduli": extra_moduli, "extra_units_when_coprime": [1,5,7,17,19],
            "modulus_and_unit_pairs": len(work), "tested_components": component_count,
            "nonsaturated_whole_modulus_fibers_checked": checked,
            "largest_observed_saturated_local_trace_count": max_sat,
            "sample_outputs_at_product_one": examples}


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
