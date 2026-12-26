#!/usr/bin/env python3
"""Check base-dependent digit identities and the two scaling counterexamples.

The program uses exact integer arithmetic. Its sample ranges are finite.
Use --output to specify the destination of the JSON results.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import sys


def check(condition: bool, detail: object) -> None:
    """Keep checks active even if Python is invoked with -O."""
    if not condition:
        raise AssertionError(detail)


def factor(n: int) -> list[tuple[int, int]]:
    out = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            a = 0
            while n % p == 0:
                n //= p
                a += 1
            out.append((p, a))
        p += 1
    if n > 1:
        out.append((n, 1))
    return out


def valuation(n: int, p: int) -> int:
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def phi(n: int) -> int:
    result = n
    for p, _ in factor(n):
        result = result // p * (p - 1)
    return result


def direct_digit(b: int, n: int) -> int:
    """Definition oracle: form n**n, remove powers of b, then reduce."""
    value = pow(n, n)
    while value % b == 0:
        value //= b
    return value % b


def factored_digit(b: int, n: int) -> int:
    factors = factor(b)
    valuations = [valuation(n, p) for p, _ in factors]
    exponent = min(
        n * c // a for c, (_, a) in zip(valuations, factors)
    )
    unit = n
    for c, (p, _) in zip(valuations, factors):
        unit //= p**c
    result = pow(unit, n, b)
    for c, (p, a) in zip(valuations, factors):
        result = result * pow(p, n * c - a * exponent, b) % b
    check(1 <= result < b, ("digit range", b, n, result))
    return result


def prime_power_digit(p: int, a: int, n: int) -> int:
    v = valuation(n, p)
    unit = n // p**v
    b = p**a
    return pow(p, v * n % a, b) * pow(unit, n, b) % b


def run_exact_checks() -> dict:
    stats = {}

    count = 0
    for b in range(2, 121):
        for n in range(1, 121):
            check(
                direct_digit(b, n) == factored_digit(b, n),
                ("definition versus factorization", b, n),
            )
            factors = factor(b)
            if len(factors) == 1:
                p, a = factors[0]
                check(
                    prime_power_digit(p, a, n) == direct_digit(b, n),
                    ("prime-power formula versus definition", p, a, n),
                )
            count += 1
    stats["full_integer_definition_vs_factored_formula"] = {
        "bases": "2..120",
        "n": "1..120",
        "cases": count,
        "pass": True,
    }

    count = 0
    for p in [2, 3, 5, 7, 11]:
        for a in range(1, 17):
            c = a
            while c % p == 0:
                c //= p
            h = c * phi(c)
            for n in range(1, 61):
                check(
                    prime_power_digit(p, a, p**a * n)
                    == prime_power_digit(p, a, p ** (a + h) * n),
                    ("corrected scaling", p, a, h, n),
                )
                count += 1
    stats["corrected_scaling"] = {
        "primes": [2, 3, 5, 7, 11],
        "exponents_a": "1..16",
        "n": "1..60",
        "cases": count,
        "pass": True,
    }

    count = 0
    for s in range(7):
        a = 2**s
        b = 2**a
        arguments = set(range(1, 501))
        arguments.update(
            2**v * unit
            for v in range(0, a + 3)
            for unit in [1, 3, 5, 7, 15, 255]
        )
        for n in arguments:
            check(
                prime_power_digit(2, a, n)
                == prime_power_digit(2, a, n + b),
                ("sufficiency period b", a, n),
            )
            count += 1
    stats["sufficiency_period_b"] = {
        "s": "0..6",
        "cases": count,
        "pass": True,
        "n_description": (
            "1..500 plus 2^v*u for 0<=v<=a+2 and "
            "u in {1,3,5,7,15,255}"
        ),
    }

    count = 0
    bases = 0
    for b in range(2, 301):
        factors = factor(b)
        if len(factors) < 2:
            continue
        bases += 1
        primes = [p for p, _ in factors]
        exponents = [a for _, a in factors]
        for candidate_period in range(1, 33):
            multiple = math.lcm(candidate_period, exponents[0])
            lower = [valuation(multiple, p) for p in primes]
            unit_part = multiple
            for p, c in zip(primes, lower):
                unit_part //= p**c
            check(
                math.gcd(unit_part, b) == 1,
                ("unit part of M", b, candidate_period),
            )
            for target in [0, 1]:
                chosen = lower.copy()
                for j in range(len(factors)):
                    if j != target:
                        chosen[j] = max(
                            chosen[j],
                            exponents[j] * chosen[target]
                            // exponents[target]
                            + 1,
                        )
                for unit in [1, 1 + b, 1 + 2 * b]:
                    n = unit_part * unit
                    for p, c in zip(primes, chosen):
                        n *= p**c
                    check(
                        n % multiple == 0
                        and [valuation(n, p) for p in primes] == chosen,
                        ("prescribed valuations", b, candidate_period, target, unit),
                    )
                    removed = min(
                        n * c // a for c, a in zip(chosen, exponents)
                    )
                    residual = [
                        n * c - a * removed
                        for c, a in zip(chosen, exponents)
                    ]
                    check(
                        all(value >= 0 for value in residual),
                        ("nonnegative valuations", b, candidate_period, target, unit),
                    )
                    check(
                        residual[0] == 0 if target == 0 else residual[0] > 0,
                        ("contrasting p1 divisibility", b, candidate_period, target, unit),
                    )
                    count += 1
    stats["mixed_base_two_valuation_constructions"] = {
        "bases_max": 300,
        "qualifying_bases": bases,
        "period_candidates": "1..32",
        "instances": count,
        "pass": True,
    }

    counterexamples = [
        {
            "p": 2,
            "a": 3,
            "n": 1,
            "first_argument": 8,
            "second_argument": 32,
            "digits": [direct_digit(8, 8), direct_digit(8, 32)],
        },
        {
            "p": 3,
            "a": 2,
            "n": 1,
            "first_argument": 9,
            "second_argument": 27,
            "digits": [direct_digit(9, 9), direct_digit(9, 27)],
        },
    ]
    check(counterexamples[0]["digits"] == [1, 2], "Lemma 5: p=2, a=3")
    check(counterexamples[1]["digits"] == [1, 3], "Lemma 5: p=3, a=2")
    stats["preprint_lemma5_counterexamples"] = counterexamples
    return stats


def main() -> None:
    script = Path(__file__).resolve()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=script.with_name("grau_oller2014_periodicity_exact_checks.json"),
        help="JSON result path (default: beside this script)",
    )
    args = parser.parse_args()
    results = run_exact_checks()
    report = {
        "status": "All finite checks passed",
        "full_parameter_proof": False,
        "scope": (
            "Finite exact identities, valuation constructions, and two explicit "
            "counterexamples only. These checks do not establish the infinite "
            "classification or eventual nonperiodicity."
        ),
        "dependencies": "Python standard library",
        "python_version": sys.version.split()[0],
        "script_name": script.name,
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "results": results,
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    with args.output.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(payload)
    print(payload, end="")


if __name__ == "__main__":
    main()
