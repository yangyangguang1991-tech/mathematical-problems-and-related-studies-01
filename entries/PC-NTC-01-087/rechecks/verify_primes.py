"""Verify every positive witness and its complete Pratt/elliptic proof, with Python alone."""
from functools import lru_cache
from math import gcd, isqrt, prod
from pathlib import Path
import json

root = Path(__file__).resolve().parent

def check(ok, message):
    if not ok:
        raise ValueError(message)

def point_sum(P, Q, coefficient, n):
    if P is None:
        return Q
    if Q is None:
        return P
    x, y = P
    z, w = Q
    if x == z:
        if (y + w) % n == 0:
            return None
        check(y == w, "mixed equal x-coordinates")
        numerator, denominator = 3*x*x + coefficient, 2*y
    else:
        numerator, denominator = w-y, z-x
    # Inversion can succeed only for a unit. A successful operation therefore
    # reduces to the indicated elliptic-curve operation at every prime dividing n.
    slope = numerator * pow(denominator, -1, n) % n
    out_x = (slope*slope-x-z) % n
    return out_x, (slope*(x-out_x)-y) % n

def multiple(e, P, coefficient, n):
    result = None
    while e:
        if e & 1:
            result = point_sum(result, P, coefficient, n)
        e //= 2
        if e:
            P = point_sum(P, P, coefficient, n)
    return result

def verify(root=root):
    pratt = json.loads((root / "pratt.json").read_text(encoding="utf8"))
    used = set()

    @lru_cache(maxsize=None)
    def small_prime(n):
        if n == 2:
            return
        check(2 < n < 2**64 and str(n) in pratt, "missing small prime")
        generator, factors = pratt[str(n)]
        check(len({p for p, _ in factors}) == len(factors), "repeated factor")
        check(all(2 <= p < n and e >= 1 for p, e in factors), "factor out of range")
        check(prod(p**e for p, e in factors) == n-1, "incomplete factorization")
        check(pow(generator, n-1, n) == 1, "generator fails Fermat")
        for p, _ in factors:
            small_prime(p)
            check(gcd(pow(generator, (n-1)//p, n)-1, n) == 1, "order too small")
        used.add(str(n))

    rows = []
    levels = 0
    params = set()
    for path in sorted((root / "certificates").glob("k*_x*.json")):
        k, x, u, n, proof = json.loads(path.read_text(encoding="utf8"))
        check(k in (2,4,8,16,32,64,128) and x > 1 and u >= 1, "unexpected parameters")
        check((k,x) not in params and path.name == f"k{k}_x{x}.json", "duplicate witness")
        params.add((k,x))
        check(sum(t**k for t in range(u, u+x)) == n, "wrong power sum")
        target = n
        if isinstance(proof, int):
            check(target == proof, "mismatched scalar proof")
        else:
            check(isinstance(proof,list) and len(proof)>0, "empty certificate")
            for N, trace, cofactor, coefficient, P in proof:
                check(N == target and N > 3 and gcd(N,6) == 1, "wrong curve modulus")
                check(trace*trace < 4*N and cofactor > 0, "trace or cofactor out of range")
                order = N + 1 - trace
                q, remainder = divmod(order, cofactor)
                check(remainder == 0 and q < N, "invalid descending chain")
                # Conservative exact bound, sufficient for all stored certificates.
                ceiling = isqrt(isqrt(N)) + 1
                check(q > (ceiling+1)**2, "Hasse threshold unmet")
                X, Y = P
                P = X % N, Y % N
                b = (Y*Y-X**3-coefficient*X) % N
                check(gcd(4*coefficient**3 + 27*b*b, N) == 1, "singular reduction")
                R = multiple(cofactor, P, coefficient, N)
                check(R is not None, "point of order too small")
                check(multiple(q, R, coefficient, N) is None, "order relation failed")
                target = q
                levels += 1
        small_prime(target)
        rows.append({"exponent":k,"length":x,"start":u,"bits":n.bit_length()})
    expected = {(k,x) for k,D in [(2,6),(4,30),(8,30),(16,510),(32,510),(64,510),(128,510)]
                for x in range(2,D+1) if D%x == 0}
    check(expected == params and used == set(pratt), "coverage mismatch")
    rows.sort(key=lambda item:(item["exponent"],item["length"]))
    return {"witnesses":len(rows),"elliptic_steps":levels,"pratt_nodes":len(used),
            "largest_bit_length":max(r["bits"] for r in rows),
            "largest_start":max(r["start"] for r in rows),"rows":rows}

if __name__ == "__main__":
    print(json.dumps(verify(), indent=2))
