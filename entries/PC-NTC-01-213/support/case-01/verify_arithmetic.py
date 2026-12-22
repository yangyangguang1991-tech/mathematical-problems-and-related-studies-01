"""Exact integer checks for the missing-integer parity differences. Python 3.9+."""
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import json


def product_coefficients(c, limit):
    result = [1] + [0] * limit
    for part in range(1, limit + 1):
        # Divide by 1+q^part, then multiply by 1+c q^part.
        for n in range(part, limit + 1):
            result[n] -= result[n-part]
        for n in range(limit, part-1, -1):
            result[n] += c * result[n-part]
    return result


def marked_partitions(limit, c):
    total = [0] * (limit + 1)

    def visit(size, largest, distinct, weight):
        total[size] += (-1 if (largest-distinct) % 2 else 1) * weight
        for new_part in range(max(1, largest), limit-size+1):
            new_size = new_part != largest
            visit(size+new_part, new_part, distinct+new_size,
                  weight * (c-1) if new_size else weight)

    visit(0, 0, 0, 1)
    return total


def factors(n):
    result = {}
    prime = 2
    while prime * prime <= n:
        if n % prime == 0:
            exponent = 0
            while n % prime == 0:
                n //= prime
                exponent += 1
            result[prime] = exponent
        prime = 3 if prime == 2 else prime + 2
    if n > 1:
        result[n] = 1
    return result


def exceptional(n):
    odd = [(p, a) for p, a in factors(n).items() if a % 2]
    if not odd:
        return True
    if len(odd) != 1:
        return False
    p, a = odd[0]
    return a % 4 == (3 if p == 2 else 1)


def class_type(m, b):
    d = gcd(m, b)
    df = factors(d)
    forced = [(p, df.get(p, 0)) for p, a in factors(m).items()
              if df.get(p, 0) < a and df.get(p, 0) % 2]
    if not forced:
        return "prime", 0, []
    if len(forced) > 1:
        return "zero", 0, []
    p, a = forced[0]
    if a % 4 != (3 if p == 2 else 1):
        return "zero", p, []
    roots = [r for r in range(m) if (p*r*r-b) % m == 0]
    return ("square-root" if roots else "zero"), p, roots


def prime_class_factor(m, b):
    """C / zeta(2), as a reduced rational, including value zero."""
    d = gcd(m, b)
    df = factors(d)
    multiplier = Fraction(1)
    phi = m // d
    for p in factors(m // d):
        phi -= phi // p
    for p, a in factors(m).items():
        e = df.get(p, 0)
        if e == a:
            multiplier /= p ** (2*((a+1)//2))
        elif e % 2:
            return Fraction(0)
        else:
            multiplier *= Fraction(p*p-1, p ** (e+2))
    return multiplier / phi


def certify():
    limit = 5000
    a2, a3 = [product_coefficients(c, limit) for c in (2, 3)]
    table_hashes = {}
    from hashlib import sha256
    for c, row, entry in ((2, a2, "268498"), (3, a3, "268499")):
        assert row[:37] == marked_partitions(36, c)
        path = Path(__file__).parent / "sources" / ("b"+entry+".txt")
        data = path.read_bytes()
        pairs = [tuple(map(int, line.split())) for line in data.decode().splitlines()
                 if line.strip() and not line.lstrip().startswith("#")]
        assert pairs == list(enumerate(row))
        table_hashes[entry] = sha256(data).hexdigest()
    tau = [0] * (limit+1)
    for part in range(1, limit+1):
        for multiple in range(part, limit+1, part):
            tau[multiple] += 1
    for n in range(1, limit+1):
        root = isqrt(n)
        square_term = 2*(-1)**root if root*root == n else 0
        weighted = sum((-1)**s * tau[n-s*s] for s in range(1, isqrt(n-1)+1))
        target9 = square_term + 3*(tau[n]+2*weighted)
        double_square = 2*isqrt(n//2)**2 == n
        target16 = square_term + 4*tau[n] + 8*double_square
        assert (a2[n]-target9) % 9 == 0 and (a3[n]-target16) % 16 == 0
        assert bool(a3[n] % 16) == exceptional(n)
    class_counts = {"zero": 0, "square-root": 0, "prime": 0}
    for m in range(1, 97):
        for b in range(m):
            kind, p, roots = class_type(m, b)
            class_counts[kind] += 1
            assert bool(prime_class_factor(m,b)) == (kind == "prime")
            actual = [n for n in range(b or m, limit+1, m) if a3[n] % 16]
            if kind == "zero":
                assert not actual
            elif kind == "square-root":
                predicted = [p*r*r for r in range(1,isqrt(limit//p)+1) if r%m in roots]
                assert actual == predicted
        assert sum((prime_class_factor(m,b) for b in range(m)), Fraction(0)) == 1
    examples = []
    for m,b in [(1,0),(4,2),(8,3),(8,4),(9,3),(12,3),(16,8),(27,9),(30,6)]:
        kind, p, roots = class_type(m,b)
        examples.append(dict(m=m,b=b,kind=kind,p=p,roots=roots,
                             prime_density_over_zeta2=str(prime_class_factor(m,b)),
                             exceptions_through_5000=sum(bool(a3[n]%16)
                                 for n in range(b or m,limit+1,m))))
    return dict(product_and_OEIS_through=limit, marked_partitions_through=36,
                congruences_through=limit, max_AP_modulus=96,
                classes_checked=sum(class_counts.values()), classes_by_type=class_counts,
                exceptional_through_5000=sum(bool(v%16) for v in a3[1:]),
                source_table_sha256=table_hashes, examples=examples)


if __name__ == "__main__":
    print(json.dumps(certify(), indent=2))
