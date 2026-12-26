"""Check exact certificates and coefficient identities against finite sign samples.

The floating samples are corroborating diagnostics. The proofs and the
directed rational interval calculation supply the exact whole-line counts.
"""

from collections import Counter
import json
from math import cos, exp

from verify import certificate, coefficient_table


def direct_real(t, m, kind):
    if kind == "five":
        return 4 * cos(m * t) + exp(t) / 2 + 4 / exp(t)
    y = exp(t)
    power = 1 if kind == "even" else 3
    return y ** power / 2 - y ** 2 / 4 - 4 / y ** 2 - 2 * cos(m * t)


def sample_count(m, kind):
    # All roots lie in (0,2). This sample is a corroborating calculation only.
    parts = max(512, 64 * m)
    prev = direct_real(0, m, kind)
    total = 0
    for j in range(1, parts + 1):
        val = direct_real(2 * j / parts, m, kind)
        if val == 0:
            continue
        total += (prev < 0) != (val < 0)
        prev = val
    return total


def main():
    checked = 0
    sampled = 0
    max_candidates = Counter()
    for terms, targets in [(5, range(0, 51, 2)), (6, range(51))]:
        for target in targets:
            r = certificate(terms, target)
            assert r["zeros"] == 2 * r["lattice_count"] + (r["family"] == "odd")
            assert sample_count(r["frequency"], r["family"]) == target
            lo, hi = r["candidate_range"]
            assert lo <= r["frequency"] <= hi
            group = r["family"]
            max_candidates[group] = max(max_candidates[group], hi - lo + 1)
            checked += 1
            sampled += 1
    # Check the association of each fixed coefficient with an angular frequency
    # even when the two lists of real parts sort differently.
    for k in range(6, 71):
        d = k - 4
        even = {(a, b): c for a, b, c in coefficient_table(k, "even")}
        odd = {(a, b): c for a, b, c in coefficient_table(k, "odd")}
        for (a, b), c in even.items():
            assert odd[(a + 2 if a % 2 else a, b)] == c
        assert len(even) == len(odd) == d + 4
    # Product identity from the four-term exceptional-frequency example.
    assert (2*1**2 - 5*1 + 2) != 0
    from fractions import Fraction
    for u in (Fraction(1, 2), Fraction(2)):
        assert 2*(u*u+u+1) == 7*u
    print(json.dumps({"exact_frequency_certificates": checked, "floating_sign_checks": sampled,
                      "targets_through": 50, "coefficient_vectors_across_both_parities": 65,
                      "largest_observed_candidate_counts": dict(max_candidates)}, indent=2))


if __name__ == "__main__":
    main()
