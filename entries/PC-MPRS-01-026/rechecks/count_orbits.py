"""Recount A205531 using norm subgroups, explicit field elements and both signs."""
from pathlib import Path
from math import gcd, isqrt, prod
import json
import csv
import sys

if not __debug__:
    raise RuntimeError("Enable assertions.")

folder = Path(__file__).resolve().parents[1] / "code" / "transition"
if len(sys.argv) == 2:
    folder = Path(sys.argv[1])
data = json.loads((folder / "witness.json").read_text(encoding="utf-8"))
N = int(data["N"])
y0 = int(data["y"])


def prime_factors(n):
    out = []
    for j in range(2, isqrt(n)+1):
        if n % j == 0:
            out.append(j)
            while n % j == 0:
                n //= j
    if n > 1:
        out.append(n)
    return out


def symbol(v, p):
    s = pow(v, (p-1)//2, p)
    return -1 if s == p-1 else s


def exchanged(p, t, exponent):
    # In the basis 1, X with X^2=tX-1, require (2+X)^N=2+t-X.
    if (5+2*t) % p == 0:
        return False
    a, b, u, v = 1, 0, 2, 1
    while exponent:
        if exponent & 1:
            a, b = (a*u-b*v) % p, (a*v+b*u+t*b*v) % p
        u, v = (u*u-v*v) % p, (2*u*v+t*v*v) % p
        exponent //= 2
    return a == (2+t) % p and b == p-1


def subgroup(p, m):
    divisors = prime_factors(m)
    for x in range(2, p):
        u = pow(x, (p-1)//m, p)
        if all(pow(u, m//l, p) != 1 for l in divisors):
            break
    else:
        raise ArithmeticError("generator")
    a = 1
    for _ in range(m):
        yield a
        a = a*u % p
    assert a == 1


def inert_traces(p, m, e):
    # Enumerate the norm-one subgroup directly in F_p[sqrt(e)].
    def times(x, y):
        return (x[0]*y[0]+e*x[1]*y[1]) % p, (x[1]*y[0]+x[0]*y[1]) % p

    def power(x, n):
        r = (1, 0)
        while n:
            if n % 2:
                r = times(r, x)
            x = times(x, x)
            n //= 2
        return r

    divisors = prime_factors(m)
    for i in range(p):
        w = power((i, 1), (p*p-1)//m)
        if all(power(w, m//q) != (1, 0) for q in divisors):
            break
    else:
        raise ArithmeticError("field generator")
    assert power(w, m) == (1, 0)
    z = (1, 0)
    tr = set()
    for _ in range(m//2+1):
        tr.add(2*z[0] % p)
        z = times(z, w)
    assert len(tr) == m//2+1
    return tr


def root_function(p, nonresidue):
    s, odd = 0, p-1
    while odd % 2 == 0:
        odd //= 2
        s += 1
    # Recover the even exponent of the 2-primary component one bit at a time.
    v = pow(nonresidue, odd, p)
    z = [pow(v, -(1 << j), p) for j in range(s)]

    def root(a):
        if not a:
            return 0
        if symbol(a, p) != 1:
            return None
        x = pow(a, (odd+1)//2, p)
        b = pow(a, odd, p)
        for j in range(1, s):
            if pow(b, 1 << (s-1-j), p) == p-1:
                b = b*z[j] % p
                x = x*z[j-1] % p
        assert x*x % p == a
        return x
    return root


def from_traces(p, traces, root):
    for t in traces:
        r = root((t+2)*(t-1) % p)
        if r is not None:
            for y in {(t-2+r) % p, (t-2-r) % p}:
                if (5-2*y) % p and ((y*y-4*y+6)*pow(5-2*y, -1, p)) % p in traces:
                    yield y


def count(p):
    m, d = gcd(N-1, p-1), gcd(N+1, p-1)
    ex = N % (p*p-1)
    e = next(i for i in range(2, p) if symbol(i, p) == -1)
    root = root_function(p, e)
    pos = {(r+pow(r, -1, p)) % p for r in subgroup(p, d)}
    split = set(from_traces(p, pos, root))
    if p < 20000:
        candidates = range(p)
    elif m != p-1:
        half = (p+1)//2
        candidates = ((a-5)*half % p for a in subgroup(p, m)
                      if pow(10-a, m, p) == 1)
    else:
        s = gcd((N-p)//(p-1), p+1)
        candidates = from_traces(p, inert_traces(p, s, e), root)
    hits = {y for y in candidates if symbol(y*y-4, p) == -1
            and exchanged(p, y, ex) and exchanged(p, -y, ex)}
    good = {y for y in split if symbol(y*y-4, p) == 1
            and exchanged(p, y, ex) and exchanged(p, -y, ex)}
    assert y0 % p in hits
    assert {(-y) % p for y in hits} == hits
    if p < 20000:
        assert hits | good == {y for y in range(p) if (y*y-4) % p
                               and exchanged(p, y, ex) and exchanged(p, -y, ex)}
    return len(hits), len(good), 0 in hits


def main():
    primes = data["primes"]
    assert len(primes) == len(set(primes)) == 57 and prod(primes) == N
    assert all(prime_factors(p) == [p] for p in primes)
    assert exchanged(N, y0, N) and exchanged(N, -y0, N)
    # Compare the table only after all local sets have been counted.
    counts = {p: count(p) for p in primes}
    with (folder / "local-counts.csv").open(encoding="utf-8-sig") as f:
        stored = {int(row["p"]): (int(row["inert_count"]), int(row["split_count"]))
                  for row in csv.DictReader(f)}
    assert stored == {p: c[:2] for p, c in counts.items()}
    assert all(c[1] == 0 for c in counts.values())
    assert [p for p, c in counts.items() if c[2]] == [11131]
    size = prod(c[0] for c in counts.values())
    unit = prod(c[0]-int(c[2]) for c in counts.values())
    print("local rows", len(counts))
    print("all", size)
    print("units", unit)
    print("gcd 11131", size-unit)
    print("independent sign orbits", unit//2**57, (size-unit)//2**56)


if __name__ == "__main__":
    main()
