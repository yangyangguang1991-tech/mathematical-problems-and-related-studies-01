"""Independent CRT audit. Only the 28 prescribed local tables are assumed."""
from pathlib import Path
import hashlib
import json
import math
import numpy as np


ROOT = Path(__file__).resolve().parent
LOCAL = ROOT / "local.json"
SOURCE = ROOT.parent / "transition" / "witness.json"
PRIMES = (
    892372051, 10584001, 8646751, 8443621, 7623211, 1619551, 1060201,
    968437, 937571, 737857, 54001, 40897, 35281, 61636457, 18553501,
    3690257, 1406443, 827, 339151, 299107, 78301, 2013761, 257, 22273,
    935988481, 23321, 15391, 16638751,
)
M = math.prod(PRIMES)
Q = 1 << 64
RADIUS = 100_000
BLOCK = 131_072


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def read_inputs():
    raw = json.loads(LOCAL.read_text(encoding="utf-8"))
    n = int(json.loads(SOURCE.read_text(encoding="utf-8"))["N"])
    require(tuple(map(int, list(raw)[:28])) == PRIMES, "ordering of local tables")
    require(n % M == 0 and len(set(PRIMES)) == 28, "M must divide N")
    table = {}
    for p in PRIMES:
        require(p > 2 and all(p % k for k in range(2, math.isqrt(p) + 1)), "prime")
        choices = tuple(raw[str(p)])
        require(choices and len(set(choices)) == len(choices), "distinct roots")
        require(all(type(x) is int and 0 < x < p for x in choices), "root range")
        require({p-x for x in choices} == set(choices), "symmetry")
        table[p] = choices
    require(len(table[PRIMES[0]]) == 2, "sign reduction")
    canonical = json.dumps([[p, table[p]] for p in PRIMES], separators=(",", ":"))
    print("sha256(N in decimal)", hashlib.sha256(str(n).encode("ascii")).hexdigest())
    print("sha256(selected tables)", hashlib.sha256(canonical.encode("ascii")).hexdigest())
    print("M", M)
    print("all choices", math.prod(map(len, table.values())))
    # Exactly one of each pair of opposite complete tuples has this first root.
    table[PRIMES[0]] = table[PRIMES[0]][:1]
    return table


def make_terms(table):
    exact = {}
    for p, values in table.items():
        # Inverse via Fermat. Each exact weight is zero at all other primes.
        step = M // p
        weight = step * pow(step, p - 2, p)
        require(weight % p == 1 and weight % step == 0, "CRT basis")
        exact[p] = tuple((x * weight) % M for x in values)
    return exact


def build(group, terms):
    # Unsigned array arithmetic performs the reduction modulo 2**64.
    # Flatten in C order, with the last radix varying fastest.
    result = np.zeros(1, dtype=np.uint64)
    for p in group:
        row = np.array([(v << 64) // M for v in terms[p]], dtype=np.uint64)
        result = np.add.outer(result, row).ravel()
    return result


def decode(group, index, table):
    choices = {}
    for p in reversed(group):
        index, choices[p] = divmod(index, len(table[p]))
    require(index == 0, "mixed radix overflow")
    return choices


def circular(value, modulus):
    r = value % modulus
    return min(r, modulus-r)


def search(table, terms):
    # One-based odd positions, exchanging #3 with #22.
    positions = (set(range(1, 29, 2)) - {3}) | {22}
    left = tuple(p for i, p in enumerate(PRIMES, 1) if i in positions)
    right = tuple(p for p in PRIMES if p not in left)
    b = build(right, terms)
    np.negative(b, out=b)
    order = np.argsort(b, kind="quicksort")
    b = b[order]
    a = build(left, terms)
    print("left", left)
    print("right", right)
    print("sizes", len(a), len(b), len(a) * len(b), flush=True)
    require(len(a) * len(b) == math.prod(map(len, table.values())), "coverage")
    candidates = []
    for base in range(0, len(a), BLOCK):
        start = a[base:base+BLOCK] - np.uint64(RADIUS)
        j = np.searchsorted(b, start, side="left")
        j[j == len(b)] = 0
        # The clockwise successor is the first point in the closed arc, if any.
        hits = np.flatnonzero(b[j] - start <= np.uint64(2 * RADIUS))
        for k in map(int, hits):
            pos = int(j[k])
            for _ in range(len(b)):
                if (int(b[pos]) - int(start[k])) % Q > 2 * RADIUS:
                    break
                ix = decode(left, base + k, table)
                ix.update(decode(right, int(order[pos]), table))
                weights = [terms[p][ix[p]] for p in PRIMES]
                selected = [table[p][ix[p]] for p in PRIMES]
                r = sum(weights) % M
                signed = r if r <= M // 2 else r - M
                require(all(signed % p == x for p, x in zip(PRIMES, selected)), "CRT recovery")
                d64 = circular(sum((v << 64) // M for v in weights), Q)
                require(d64 == circular(int(a[base+k]) - int(b[pos]), Q), "grid recovery")
                require(d64 <= RADIUS, "arc boundary")
                nearest = sum(((v << 63) + M//2) // M for v in weights)
                d63 = circular(nearest, 1 << 63)
                candidates.append((abs(signed), d64, d63, signed, selected))
                pos = (pos + 1) % len(b)
    return candidates


def main():
    table = read_inputs()
    candidates = search(table, make_terms(table))
    require(candidates, "empty arc search")
    candidates.sort()
    for item in candidates:
        print("candidate: abs, floor64, nearest63, signed, local choices", item)
    size = len(PRIMES)
    outside = RADIUS + 1 - size
    best = candidates[0][0]
    nearest_distance = min(row[2] for row in candidates)
    # For every omitted pair the exact distance on the Q-grid exceeds outside.
    # Its nearest-round distance on the Q/2-grid exceeds (outside-size)/2.
    require(Q * best < outside * M, "need a wider search for the exact CRT minimum")
    require(2 * nearest_distance < outside - size, "need a wider search for nearest rounding")
    require(best > 10**150, "target lower bound")
    print("pairs inside arc", len(candidates))
    print("exact minimum", best)
    print("multiplicity including both signs", 2 * sum(t[0] == best for t in candidates))
    print("minimum on nearest63 grid", nearest_distance)
    print("nearest63 certified integer lower bound", ((2*nearest_distance-size)*M+Q-1)//Q)


if __name__ == "__main__":
    main()
