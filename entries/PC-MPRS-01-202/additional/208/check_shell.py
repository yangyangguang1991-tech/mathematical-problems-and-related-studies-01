"""Exact coefficient and transfer checks for the JRMS conjectures about 1-shell TSPPs."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys


def divisor_sums(limit):
    result = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            result[n] += d
    return result


def products(j, sigma):
    # H_j = q^(6j+1) E(q^12)^(3+24j) / E(q^6)^(2+24j).
    kernel = [(2 + 24*j)*term - ((6 + 48*j)*sigma[n//2] if n % 2 == 0 else 0)
              for n, term in enumerate(sigma)]
    out = [1]
    for n in range(1, len(kernel)):
        numerator = sum(kernel[k]*out[n-k] for k in range(1, n+1))
        q, rem = divmod(numerator, n)
        assert rem == 0
        out.append(q)
    return out


def character(n):
    return (0, 1, -1, -1, 1)[n % 5]


def saw(a, m):
    return Fraction(a % m, m) - Fraction(1, 2) if a % m else 0


def eta_phase(a, c, d):
    # Multiplier exp(pi*i*eta_phase) for c>0.
    return (Fraction(a+d, 12*c) - Fraction(1, 4)
            - sum(saw(k, c)*saw(k*d, c) for k in range(1, c)))


def phases():
    rows = []
    for h in range(25):
        upper = eta_phase(25,2,1)-eta_phase(1,2,48*h+25)
        lower = eta_phase(25,1,1)-eta_phase(1,1,48*h+25)
        assert (3*lower-2*upper) % 2 == (3*upper-2*lower) % 2 == 0
    for h in range(1,5):
        d = 48*h+5
        a = pow(d, -1, 10)
        upper = eta_phase(5*a,2,1)-eta_phase(a,10,d)
        lower = eta_phase(5*a,1,1)-eta_phase(a,5,d)
        pair = [int((3*lower-2*upper) % 2), int((3*upper-2*lower) % 2)]
        assert (-1)**pair[0] == character(h) and (-1)**pair[1] == -character(h)
        rows.append([h, a, d, *pair])
    return rows


def vector_product(matrix, vector, modulus):
    return [sum(a*b for a,b in zip(row, vector)) % modulus for row in matrix]


def square(matrix, modulus):
    cols = list(zip(*matrix))
    return [[sum(a*b for a,b in zip(row, col)) % modulus for col in cols] for row in matrix]


def calculate():
    precision = 48
    modulus = 1 << precision
    size = (precision + 11)//12
    base_indices = list(range(1,182,6))
    primes_to_five = [u for u in range(5,66,6) if u % 5]
    largest = max(max(base_indices)*25, 5*max(primes_to_five), 25*(6*size+1))
    sigma = divisor_sums(largest//6+1)
    coeffs = [products(j, sigma) for j in range(size)]

    def coeff(j, n):
        return coeffs[j][(n-1)//6-j] if n >= 6*j+1 and n % 6 == 1 else 0

    def evaluation(m):
        return [coeff(j,m) % modulus for j in range(size)]

    # In column j the coefficient of H_h is determined at q^(6h+1).
    columns = []
    for j in range(size):
        col = []
        for h in range(size):
            m = 6*h+1
            value = 5*coeff(j,25*m) + character(m)*coeff(j,m)
            if m % 25 == 0:
                value += coeff(j,m//25)
            col.append(value - sum(a*coeff(i,m) for i,a in enumerate(col)))
            assert col[h] % (1 << max(0,12*(h-j))) == 0
        assert col[j] % 2 == 0
        columns.append(col)
    assert columns[0] == [26, 4096, 0, 0]
    g0 = coeffs[0]
    base_residues = [g0[104] % 8, g0[729] % 8, g0[229] % 8]
    assert base_residues == [5, 2, 0]
    inv = pow(5,-1,modulus)
    transfer = []
    for j, col in enumerate(columns):
        transfer.append([a*inv % modulus for a in col]
                        + [(-inv if h == j else 0) % modulus for h in range(size)])
    for j in range(size):
        transfer.append([int(j == h) for h in range(size)] + [0]*size)

    # Repeated squaring is valid after truncation for the coefficient of H_0
    # being tested. Any path reaching index 'size' already contains 2^(12*size).
    power = transfer
    checks, sharp = 0, []
    for alpha in range(1, precision-2):
        power = square(power, modulus)
        e = 1 << (alpha+1)
        m0 = 2*e
        for m in base_indices:
            pair = evaluation(25*m) + evaluation(m)
            out = vector_product(power, pair, modulus)[size]
            assert (out-(1+e)*coeff(0,m)) % m0 == 0
            if m == 1:
                assert (out-(1+e)) % (2*m0) == m0
            checks += 1
        for u in primes_to_five:
            pair = evaluation(5*u) + [0]*size
            out = vector_product(power, pair, modulus)[size]
            assert out % m0 == 0
            if u in (11,17,53,29):
                assert out % (2*m0) == m0
            checks += 1
        if alpha in (1,2,7,10,24,45):
            sharp.append([alpha, m0, m0*2])

    odd_part_checks = 0
    samples = [(m,evaluation(25*m) + evaluation(m),False) for m in base_indices]
    samples += [(u,evaluation(5*u)+[0]*size,True) for u in primes_to_five]
    for d in (0,1,2,3,7,13,24,41):
        for odd in (3,5,7,9,15,17,31,101):
            ell = odd << d
            e = 4*ell
            required = 8 << d
            exponent = 2*ell
            powers = []
            factor = transfer
            while exponent:
                if exponent % 2:
                    powers.append(factor)
                factor = square(factor, modulus)
                exponent //= 2
            for key, pair, off in samples:
                vec = pair
                for factor in powers:
                    vec = vector_product(factor, vec, modulus)
                delta = vec[size] if off else vec[size]-(1+e)*coeff(0,key)
                assert delta % required == 0
                if (off and key in (11,17,53,29)) or (not off and key == 1):
                    assert delta % (2*required) == required
                odd_part_checks += 1
    return {"precision_bits": precision, "matrix_size": size, "alpha_from": 1,
            "alpha_to": precision-3, "residue_checks": checks,
            "non_dyadic_checks": odd_part_checks, "chern_base_mod8": base_residues,
            "first_hecke_column": columns[0], "eta_phase_table": phases(),
            "g104": coeffs[0][104], "first_odd_branch_g_values":
                [[u,coeff(0,5*u)] for u in (11,17,53,29)], "sharp_examples": sharp,
            "integer_columns_sha256": hashlib.sha256(json.dumps(columns).encode()).hexdigest()}


if __name__ == "__main__":
    summary = calculate()
    source = Path(__file__).with_name("shell_checks.json")
    if sys.argv[1:] == ["--write"]:
        source.write_text(json.dumps(summary, indent=2)+"\n", encoding="utf8")
    else:
        assert summary == json.loads(source.read_bytes())
    print("Tang JRMS:", summary["residue_checks"], "checks at all 45 sampled layers passed.")
