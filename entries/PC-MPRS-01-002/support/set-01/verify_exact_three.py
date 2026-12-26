"""Construct an odd initial member of exactly three consecutive abundant numbers."""
from fractions import Fraction
from math import isqrt, prod
from pathlib import Path
import json
from odd_arithmetic import odd_primes


def build():
    groups = [[], []]
    margins = [Fraction(1), Fraction(1)]
    for p in odd_primes(10000):
        if p == 3:
            continue
        exponent = 4 if p <= 11 else 3 if p <= 23 else 2 if p <= 47 else 1
        side = 0 if margins[0] <= margins[1] else 1
        power = p**exponent
        groups[side].append((p, exponent))
        margins[side] *= Fraction((p*power-1)//(p-1), power)
        if min(margins)>2:
            end = p
            break
    else:
        raise ValueError("Need a longer prime list.")
    d, e = (prod(p**j for p,j in group) for group in groups)
    # n = d*v, n+2 divisible by e, n = 11 mod 12.
    t = (-2*pow(d,-1,e)) % e
    base = d*t
    de = d*e
    n = base+de*((11-base)*pow(de,-1,12) % 12)
    assert 0<n<12*de and n % 12 == 11 and n % d == (n+2) % e == 0
    assert {p for row in groups for p,j in row} == set(odd_primes(end))-{3}
    assert (n+1)%6 == 0 and n+1>6
    counts=[]
    for neighbor in (n-1,n+3):
        assert neighbor % 4 == 2
        odd = neighbor//2
        assert all(odd % p for p in odd_primes(end))
        count, power = 0, 1
        while power*(end+1) <= odd:
            count += 1
            power *= end+1
        assert 3*(end+1)**count < 4*end**count
        counts.append(count)
    lower_primes = [p for p in odd_primes(821) if p >= 5]
    assert len(lower_primes) == 140
    pmin = prod(lower_primes)
    phimin = prod(p-1 for p in lower_primes)
    assert pmin//821 <= 4*(phimin//820) and pmin > 4*phimin
    least_bound = isqrt(pmin)
    assert least_bound**2 < pmin+1 < (least_bound+1)**2
    assert least_bound > 64847*10**164
    return {"odd_start":str(n), "digits":len(str(n)), "last_prime":end,
            "left_odd_core":str(d), "right_odd_core":str(e),
            "block_sizes":[len(row) for row in groups], "tail_factor_bounds":counts,
            "pattern_from_n_minus_1":"deficient, abundant, abundant, abundant, deficient"}


if __name__=="__main__":
    result=build()
    path=Path(__file__).with_name("exact_three.json")
    if path.exists():
        assert json.loads(path.read_bytes()) == result
    else:
        path.write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    print("Certified odd start of an exact triple:", result["digits"], "digits,",
          "last prime", result["last_prime"], "endpoint factor bounds", result["tail_factor_bounds"])
