"""Check the modular arithmetic in the irrationality argument.

The article treats general parameters. This program uses modular powers
to test the residue classes, counterexamples and factorial shifts.
"""
from pathlib import Path
from math import factorial
import hashlib
import json


def strip_decimal_zeros(n):
    assert n > 0
    while n % 10 == 0:
        n //= 10
    return n


def adjacent_self_power_digit(n):
    return pow(strip_decimal_zeros(n), n, 100) // 10


def run():
    residue_cases = 0
    for residue in range(1, 100):
        if residue % 10 == 0:
            continue
        expected = 76 if residue % 2 == 0 else 25 if residue % 5 == 0 else 1
        for exponent in (100, 200, 300, 1000):
            assert pow(residue, exponent, 100) == expected
            residue_cases += 1

    witnesses = []
    for j in range(5, 31):
        n = 10**j + 400 * 25
        assert strip_decimal_zeros(n) % 10 == 1
        assert adjacent_self_power_digit(n) == 0
        witnesses.append({'lambda':25, 'j':j, 'last_nonzero_digit':1,
                          'adjacent_self_power_digit':0})

    shifts = []
    for period in range(1, 201):
        c = 100 * factorial(period + 1)
        assert c % period == 0 and c % 100 == 0
        j = max(2, len(str(c)))
        assert 10**j > c
        digit = strip_decimal_zeros(c) % 10
        assert digit in (2, 4, 6, 8)
        n = 10**j + c
        assert strip_decimal_zeros(n) % 10 == digit
        assert adjacent_self_power_digit(n) == 7
        assert adjacent_self_power_digit(10**j) == 0
        shifts.append({'candidate_period':period,'j':j,
                       'shift_last_nonzero_digit':digit,
                       'base_digit':0,'shifted_digit':7})

    result = {
        'status':'PASS',
        'scope':'Finite residue classes, counterexamples and factorial shifts.',
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'residue_cases_checked':residue_cases,
        'counterexample_checks':witnesses,
        'factorial_shift_checks':shifts,
    }
    target=Path(__file__).with_name('chu_irrationality_repair_exact_checks.json')
    target.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'residue_cases':residue_cases,
                      'counterexample_checks':len(witnesses),
                      'factorial_shift_checks':len(shifts),
                      'result':target.name},indent=2))


if __name__ == '__main__':
    run()
