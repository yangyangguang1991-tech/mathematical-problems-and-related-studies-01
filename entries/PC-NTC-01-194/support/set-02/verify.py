"""Regenerate or compare the finite certificate using exact standard-library arithmetic."""
import argparse
import json
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
import spectrum as s


@lru_cache(maxsize=None)
def trace_residues(modulus):
    return {(r+pow(r, -1, modulus)) % modulus for r in range(1, modulus)
            if gcd(r, modulus) == 1}


def direct_slope(n):
    """Stop once the whole unexamined interval is shorter than the observed gap."""
    largest = F(0)
    last = None
    c = 1
    while last is None or largest < F(1, last):
        c += 1
        if n % c in trace_residues(c):
            if last is not None:
                largest = max(largest, F(1, last)-F(1, c))
            last = c
    return largest


def crt(congruences):
    x, period = 0, 1
    for residue, modulus in congruences:
        step = ((residue-x)*pow(period,-1,modulus)) % modulus
        x += step*period
        period *= modulus
    return x, period


def sharp_example(sign, p=5, q=13):
    conditions = [(1,2), ((2 if sign == 1 else -2)+p, p*p),
                  (-2 if sign == 1 else 2,q)]
    for ell in s.primes(stop=q):
        if ell != p:
            blocked = next(r for r in range(ell) if r not in trace_residues(ell))
            conditions.append((blocked,ell))
    residue, period = crt(conditions)
    n = residue + period
    assert [c for c in range(2,q+1) if n % c in trace_residues(c)] == [p,q]
    endpoints = []
    for c in [p,q]:
        m = {(n-r-pow(r,-1,c))//c for r in range(1,c)
             if gcd(r,c)==1 and (n-r-pow(r,-1,c))%c==0}
        assert len(m)==1
        endpoints.append(m.pop())
    upper, lower = endpoints
    k = upper-lower
    assert lower > F(n,q+1) and k > lower > 0
    y = F(1,p)-F(1,q)
    assert k-n*y == sign*(2-F(2,p)-F(2,q))
    return {"trace":n,"residue":residue,"modulus":period,"K":k,"Y":str(y),"K-nY":str(k-n*y)}


def finite_equalities():
    groups = [(F(2,15),range(15,254,30),[45]),(F(1,6),range(6,23,6),[6]),
              (F(1,4),range(4,39,4),[4,12])]
    result = {}
    for target, traces, expected in groups:
        rows = [(n,s.trace_record(n)["K"]) for n in traces]
        achievers = [n for n,k in rows if F(k,n) == target]
        assert achievers == expected
        result[str(target)] = {"rows_n_K":rows,"solutions":achievers}
    return result


def check_probability_rules():
    # A full weighted power-set sum is independent of the prefix recurrence.
    conditional_counts = {}
    for p,q in [(3,5),(5,7)]:
        compulsory = {p,q,p*q}
        optional = sorted(set(s.close_basis(p,q))-compulsory)
        weights = {}
        for c in optional:
            if c == p*p:
                weights[c] = F(len(trace_residues(c)),p*len(trace_residues(p)))
            else:
                weights[c] = F(len(trace_residues(c)),c)
        by_max = {}
        for mask in range(1 << len(optional)):
            chosen = set(compulsory)
            probability = F(1)
            for i,c in enumerate(optional):
                if mask & (1 << i):
                    chosen.add(c)
                    probability *= weights[c]
                else:
                    probability *= 1-weights[c]
            y = max(s.reciprocal_gaps(sorted(chosen)))
            by_max[y] = by_max.get(y,F(0))+probability
        assert sum(by_max.values()) == 1
        assert all(s.close_weight(p,q,y)==w for y,w in by_max.items())
        conditional_counts[f"{p},{q}"] = len(by_max)
    values = {r:s.masses(F(r)) for r in ["1/6","1/4","3/10","5/14","2/15","1/3","0"]}
    assert values["2/15"]["odd_weak_mass"] == "2/5"
    assert values["1/6"]["even_weak_mass"] == "2/3"
    assert values["1/4"]["even_weak_mass"] == "1/6"
    assert values["3/10"]["even_weak_mass"] == "1/10"
    assert values["3/10"]["even_exact_equality_density"] == "1/30"
    assert values["5/14"]["even_exact_equality_density"] == "0"
    assert values["1/3"]["odd_weak_mass"] == values["0"]["odd_weak_mass"] == "0"
    return {"conditional_weighted_branches":conditional_counts, "sample_masses":values}



def certificate():
    tested = 0
    assert s.trace_record(2) == {"trace":2,"jumps":[0],"K":0,"Y":"1/6",
                                  "first_moduli":[2,3],"K/n":"0","K-nY":"-1/3"}
    for n in range(3,184):
        row = s.trace_record(n)
        y = F(row["Y"])
        assert y == direct_slope(n)
        assert abs(row["K"]-n*y) <= F(2*n,n+2)
        membership = s.membership(y)
        assert membership["odd" if n%2 else "even"] is not None
        assert membership["even" if n%2 else "odd"] is None
        tested += 1
    local = {}
    for p in s.primes(stop=32):
        p_set = trace_residues(p)
        square_set = trace_residues(p*p)
        assert len(p_set)*2 == p+1
        assert len(square_set) == p*(p-3)//2+2
        assert all((n in p_set)==s.prime_allowed(n,p) for n in range(p))
        assert all((n in square_set)==s.square_allowed(n,p) for n in range(p*p))
        local[str(p)] = [len(p_set),len(square_set)]
    even = [s.row_slope(n)[0] for n in range(0,60,2)]
    for t,w in [(F(1,6), F(2,3)),(F(1,4), F(1,6)),(F(3,10), F(1,10))]:
        assert F(even.count(t),len(even)) == w
    odd30 = [n for n in range(1,30,2) if s.row_slope(n)[0]==F(2,15)]
    assert odd30 == [5,7,13,17,23,25]
    assert s.close_spectrum(3,5) == [F(2,15)]
    assert len(s.close_spectrum(5,7)) == 11
    assert len(s.close_spectrum(7,11)) == 26
    pairs = [(F(1,6),F(1,5)-F(1,31)),(F(3,10),F(1,3)-F(1,31))]
    for even_value,odd_value in pairs:
        assert abs(even_value-odd_value) == F(1,930)
        assert s.membership(even_value)["even"] and s.membership(odd_value)["odd"]
    return {"matrix_and_direct_modulus_rows":tested,"trace_range":[3,183],
            "prime_and_square_root_class_counts":local,"odd_residues_mod_30":odd30,
            "even_first_masses":["2/3","1/6","1/10"],
            "closest_even_odd_pairs":[[str(a),str(b)] for a,b in pairs],
            "sharp_examples":[sharp_example(-1),sharp_example(1)],
            "finite_equalities":finite_equalities(), "probability_checks":check_probability_rules()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="regenerate verification.json")
    args = parser.parse_args()
    path = Path(__file__).with_name("verification.json")
    report = json.dumps(certificate(),indent=2) + "\n"
    if args.write:
        path.write_text(report,encoding="utf-8")
    elif json.loads(report) != json.loads(path.read_text(encoding="utf-8")):
        raise SystemExit("verification.json differs from the recomputed certificate")
    print("Verified direct rows, local classes, both error signs, spectrum distance, and exact equalities.")


if __name__ == "__main__":
    main()
