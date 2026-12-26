"""Independent exact modular checks for OEIS A324017 (Python 3.8+).

No third-party modules. The tower algorithm uses prime-power CRT, Euler's
theorem for units, and a capped exponent for nonunits. It does NOT assume
the stabilization claims being tested, nor iterate exponents modulo the
original modulus.

Run: python verify_tetration.py
Writes tetration_checks.json beside this script. Finite checks supplement
the proof; they do not establish a universal theorem.
"""

import json
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=None)
def factor(n):
    """Return the prime factorization of positive n by trial division."""
    result = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            result.append((p, k))
        p = 3 if p == 2 else p + 2
    if n > 1:
        result.append((n, 1))
    return tuple(result)


@lru_cache(maxsize=None)
def tower_cap(a, h, limit):
    """Return min(T_h(a), limit), without constructing a huge tower."""
    assert a >= 1 and h >= 0 and limit >= 1
    if limit == 1 or a == 1 or h == 0:
        return 1
    # threshold is the least e such that a**e >= limit.
    threshold, value = 0, 1
    while value < limit:
        value *= a
        threshold += 1
    exponent = tower_cap(a, h - 1, threshold)
    return limit if exponent == threshold else a ** exponent


@lru_cache(maxsize=None)
def tower_mod(a, h, modulus):
    """T_0=1, T_(h+1)=a**T_h modulo an arbitrary positive modulus."""
    assert a >= 1 and h >= 0 and modulus >= 1
    if modulus == 1:
        return 0
    if h == 0 or a == 1:
        return 1
    residues = []
    for p, k in factor(modulus):
        q = p ** k
        if a % p:
            phi = (p - 1) * p ** (k - 1)
            exponent = tower_mod(a, h - 1, phi)
            residue = pow(a, exponent, q)
        else:
            v, reduced = 0, a
            while reduced % p == 0:
                reduced //= p
                v += 1
            threshold = (k + v - 1) // v
            exponent = tower_cap(a, h - 1, threshold)
            residue = 0 if exponent == threshold else pow(a, exponent, q)
        residues.append((residue, q))
    # The prime-power moduli are pairwise coprime.
    result = 0
    for residue, q in residues:
        cofactor = modulus // q
        result += residue * cofactor * pow(cofactor, -1, q)
    return result % modulus


def direct_tower(a, h):
    value = 1
    for _ in range(h):
        value = a ** value
    return value


def main():
    report = {
        "source": "https://oeis.org/A324017",
        "method": "Exact integer CRT/Euler recursion; nonunit exponents capped at prime-power valuation threshold",
        "warning": "Finite computation is corroboration, not a proof of all cases.",
    }

    # Independent exact-integer checks include non-coprime bases/moduli.
    direct_cases = [(a, h) for a in range(1, 6) for h in range(4)] + [(2, 4)]
    direct_mod_checks = direct_cap_checks = 0
    for a, h in direct_cases:
        exact = direct_tower(a, h)
        for modulus in range(1, 251):
            assert tower_mod(a, h, modulus) == exact % modulus, (a, h, modulus)
            direct_mod_checks += 1
        for limit in [1, 2, 3, 4, 5, 10, 100, 1000, 65536, 10 ** 20]:
            assert tower_cap(a, h, limit) == min(exact, limit), (a, h, limit)
            direct_cap_checks += 1
    report["algorithm_crosscheck"] = {
        "base_height_pairs": direct_cases,
        "moduli": [1, 250],
        "exact_modular_comparisons_passed": direct_mod_checks,
        "capped_exponent_comparisons_passed": direct_cap_checks,
    }

    stabilization_checks = first_checks = second_checks = 0
    for n in range(2, 101):
        b, a = 2 * n, 2 * n - 1
        for m in range(1, 9):
            low, high = b ** m, b ** (m + 1)
            left, right = tower_mod(a, m, high), tower_mod(a, m + 1, high)
            assert (right - left) % low == 0, (n, m, "lower modulus")
            assert (right - left) % high != 0, (n, m, "higher modulus")
            stabilization_checks += 1
            if m >= 2:
                canonical_k = tower_mod(a, m, low)
                for multiplier in [0, 1, 3]:
                    k = canonical_k + multiplier * low
                    assert k > 1
                    assert pow(a, k, low) == canonical_k, (n, m, k)
                    first_checks += 1
                assert tower_mod(a, m, b ** 2) // b == b - 2, (n, m)
                second_checks += 1
    report["parameter_checks"] = {
        "n_inclusive": [2, 100],
        "m_inclusive_stabilization": [1, 8],
        "m_inclusive_conjectures_1_and_2": [2, 8],
        "divisibility_by_b_to_m_passed": stabilization_checks,
        "nondivisibility_by_b_to_m_plus_1_passed": stabilization_checks,
        "conjecture_1_k_representatives_per_pair": 3,
        "conjecture_1_passed": first_checks,
        "conjecture_2_passed": second_checks,
    }

    expected_rows = [
        [1, 3, 5, 7, 9, 11, 13, 15],
        [1, 11, 29, 55, 89, 131, 181, 239],
        [1, 59, 29, 119, 289, 563, 965, 1519],
        [1, 59, 1109, 3703, 5289, 16115, 25661, 13807],
        [1, 827, 3701, 7799, 45289, 57587, 332989, 669167],
        [1, 2875, 34805, 138871, 745289, 1799411, 4635581, 669167],
        [1, 15163, 128117, 1711735, 2745289, 25687283, 49812797, 67778031],
        [1, 31547, 687989, 8003191, 92745289, 419837171, 155226301, 3557438959],
    ]
    actual_rows = [[tower_mod(2*n-1, m, (2*n)**m) for n in range(1, 9)] for m in range(1, 9)]
    assert actual_rows == expected_rows, (actual_rows, expected_rows)
    report["oeis_array_check"] = {"rows_m": [1, 8], "columns_n": [1, 8], "entries_passed": 64, "rows": actual_rows}

    report["minimal_counterexample"] = {
        "n": 2, "m": 2, "modulus": 64,
        "T_m_modulus": tower_mod(3, 2, 64),
        "T_m_plus_1_modulus": tower_mod(3, 3, 64),
        "T_3_exact": direct_tower(3, 3),
        "D_2_exact": direct_tower(3, 3) - direct_tower(3, 2),
    }
    report["oeis_example_correction"] = {
        "T_3_of_11_mod_12_cubed": tower_mod(11, 3, 12 ** 3),
        "T_3_of_11_mod_12_fourth": tower_mod(11, 3, 12 ** 4),
        "T_4_of_11_mod_12_fourth": tower_mod(11, 4, 12 ** 4),
        "explanation": "563 is A(3,6), 16115 is A(4,6); the displayed OEIS example swaps coordinates and incorrectly assigns 16115 to height 3.",
    }
    # Independent built-in modular exponentiation: no recursive tower routine.
    assert pow(11, 11 ** 11, 12 ** 4) == report["oeis_example_correction"]["T_3_of_11_mod_12_fourth"] == 19571
    report["all_checks_passed"] = True
    path = Path(__file__).with_name("tetration_checks.json")
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"all_checks_passed": True, "report": str(path), "modular_crosschecks": direct_mod_checks, "stabilization_pairs": stabilization_checks, "fixed_point_checks": first_checks, "quotient_checks": second_checks, "oeis_entries": 64}, ensure_ascii=False))


if __name__ == "__main__":
    main()
