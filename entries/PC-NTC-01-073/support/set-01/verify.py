"""Integer certificates for the three-power sum. Python 3.11+, standard library."""
import argparse
import hashlib
import json
from math import gcd, isqrt
from pathlib import Path


def factors(n):
    result = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            result.append(d)
            while n % d == 0:
                n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        result.append(n)
    return result


def discrete_logs(p):
    order = p - 1
    prime_factors = factors(order)
    generator = next(g for g in range(2, p)
                     if all(pow(g, order // q, p) != 1 for q in prime_factors))
    logs = [-1] * p
    x = 1
    for i in range(order):
        logs[x] = i
        x = x * generator % p
    assert x == 1 and min(logs[1:]) == 0
    return logs


def singular_pairs(p):
    # The three units are r, r+1, r+2. Write x=(r+2)/r. Both modular
    # sums vanish iff x^t=1 and ((x+1)/2)^t=-2, where t=e-1.
    logs = discrete_logs(p)
    order = p - 1
    target = logs[p - 2]
    inv2 = (p + 1) // 2
    pairs = []
    for x in range(2, p - 1):
        step = order // gcd(logs[x], order)
        coeff = step * logs[(x + 1) * inv2 % p]
        g = gcd(coeff, order)
        if target % g:
            continue
        modulus = order // g
        first = target // g * pow(coeff // g, -1, modulus) % modulus
        r = 2 * pow(x - 1, -1, p) % p
        for j in range(first, order // step, modulus):
            pairs.append((r, (1 + step * j) % order))
    return sorted(pairs)


def brute_pairs(p):
    pairs = []
    for r in range(1, p - 2):
        bases = range(r, r + 3)
        for e in range(p - 1):
            if sum(pow(x, e, p) for x in bases) % p == 0 and \
                    sum(pow(x, (e - 1) % (p - 1), p) for x in bases) % p == 0:
                pairs.append((r, e))
    return pairs


def modular_sum(n, modulus):
    return sum(pow(n + j, n, modulus) for j in range(3)) % modulus


def certify_primes(limit):
    odd_primes = [p for p in range(3, limit + 1, 2)
                  if all(p % d for d in range(3, isqrt(p) + 1, 2))]
    count = 0
    singular_digest = hashlib.sha256()
    second_level = []
    unresolved = []
    for p in odd_primes:
        pairs = singular_pairs(p)
        if p <= 200:
            assert pairs == brute_pairs(p)
        for r, e in pairs:
            count += 1
            n = r + p * ((e - r) % (p - 1))
            residue = modular_sum(n, p * p)
            assert residue % p == 0
            singular_digest.update(f"{p},{r},{e},{n},{residue}\n".encode("ascii"))
            if residue:
                continue
            lifts = []
            for t in range(p):
                v = n + t * (p - 1) * p
                if modular_sum(v, p**3):
                    continue
                lifts.append(t)
                unresolved.append([p, r, e, t])
            second_level.append({"p": p, "r": r, "e": e, "n": n, "lifts_mod_p3": lifts})
    return {"limit": limit, "odd_primes": len(odd_primes), "first_level_singular_pairs": count,
            "sorted_lines_p_r_e_n_Smodp2_sha256": singular_digest.hexdigest(),
            "direct_brute_comparison_through": min(200, limit), "survivors_mod_p2": second_level,
            "unresolved_after_second_level": unresolved}


def block(value, b, k):
    while value % b == 0:
        value //= b
    return value % (b**k)


def sample_checks():
    decimal = []
    identities = 0
    for n in range(1, 501):
        s = sum((n+j)**n for j in range(3))
        if n <= 36:
            decimal.append(block(s, 10, 1))
        if n < 3 or n % 2 == 0:
            continue
        m = n+1
        w, rem = divmod(s, 2*m)
        assert rem == 0 and gcd(w, 2*5*7) == 1
        for b in [2, 4, 8, 10, 14, 20, 50, 70, 98, 140, 350]:
            for k in [1, 2, 3]:
                assert block(s, b, k) == w * block(2*m, b, k) % (b**k)
                identities += 1
    return {"digits_in_base_10": "".join(map(str, decimal)), "exact_block_identities": identities}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=10000)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.limit < 3:
        parser.error("the prime bound must be at least 3")
    result = {"samples": sample_checks(), "finite_prime_certificate": certify_primes(args.limit)}
    result_text = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(result_text, encoding="utf-8")
    else:
        print(result_text, end="")
