"""Reproduce the three-prime upper equality classification (standard-library Python 3.9+).
Run python three.py to recompute the classification and compare it with verification.json.
"""
import argparse
from functools import lru_cache
import json
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
K = 3

def require(condition, message):
    if not condition:
        raise ValueError(message)

def primes_up_to(limit):
    sieve = bytearray([1]) * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((limit - p*p)//p + 1)
    return [n for n in range(2, limit + 1) if sieve[n]]

def square_product(d, e):
    g = gcd(d, e)
    return (d//g)*(e//g)

def local_square(d, p):
    if p == 2:
        return d % 8 == 1
    return d % p != 0 and pow(d, (p-1)//2, p) == 1

@lru_cache(maxsize=200000)
def factor(n):
    require(n >= 1, "positive factorization required")
    factors = []
    for p in PRIMES:
        if p*p > n:
            break
        if n % p == 0:
            e = 0
            while n % p == 0:
                n //= p
                e += 1
            factors.append((p, e))
    if n > 1:
        factors.append((n, 1))
    return tuple(factors)

def divisors(factors):
    values = [1]
    for p, e in factors:
        previous = values.copy()
        for i in range(1, e+1):
            values.extend(d*p**i for d in previous)
    return values

def square_mod_prime_power(u, p, e):
    if u == 0:
        return True
    v = 0
    while v < e and u % p == 0:
        u //= p
        v += 1
    if v == e:
        return True
    if v % 2:
        return False
    if p == 2:
        return u % (2**min(3, e-v)) == 1
    return pow(u % p, (p-1)//2, p) == 1

def attainable(s, factors):
    for p, e in factors:
        if p == 2:
            if s % 2 or not square_mod_prime_power((s//2)**2 - 1, p, e):
                return False
        elif not square_mod_prime_power(s*s-4, p, e):
            return False
    return True

def low_sum(s, c):
    if s == 2:
        return True
    if s < 2 or (s//2)*(s-s//2)-1 < c:
        return False
    return any((x*(s-x)-1) % c == 0 for x in range(1, s//2+1))

def counts(c):
    sums = {x+pow(x,-1,c) for x in range(1,c) if gcd(x,c)==1}
    return len(sums), len({s % c for s in sums})

def read_tree():
    rows = json.loads((HERE/"cover.json").read_text(encoding="utf-8"))
    nodes = {tuple(row["fixed"]): row for row in rows}
    require(len(nodes) == len(rows) and () in nodes, "invalid indexing")
    seen = set()
    def visit(t):
        if t in seen:
            return
        seen.add(t)
        row = nodes[t]
        require(tuple(sorted(set(t))) == t and len(t)<=K, "invalid fixed primes")
        require(all(factor(p)==((p,1),) for p in t), "composite branch label")
        base = row["basis"]
        require(len(base) == K+1-len(t), "wrong number of independent classes")
        span = [1]
        for d in base:
            require(d>1 and all(e==1 for _,e in factor(d)) and d not in span, "dependent class")
            require(all(local_square(d,p) for p in t), "class not a local square")
            span += [square_product(a,d) for a in span]
        traces = row["traces"]
        require(len(traces) == len(span)-1, "missing trace")
        for d,s in zip(span[1:],traces):
            q, rem = divmod(s*s-4,d)
            require(s>2 and rem==0 and isqrt(q)**2==q, "wrong discriminant")
        ram = ({2}|{p for d in base for p,_ in factor(d)})-set(t)
        require(row["exceptional"] == (sorted(ram) if len(t)<K else []), "missing exception")
        if len(t)<K:
            for p in ram:
                key = tuple(sorted(t+(p,)))
                require(key in nodes, "missing child")
                visit(key)
    visit(())
    require(len(seen)==len(nodes), "unreachable node")
    return nodes

def possible_moduli(nodes):
    candidates = set()
    for t,row in nodes.items():
        mandatory = prod(t)
        forbidden = set(row["exceptional"])
        for s in row["traces"]:
            for x in range(1,s//2+1):
                value = x*(s-x)-1
                if value % mandatory:
                    continue
                for c in divisors(factor(value)):
                    if c<=1 or c in candidates or c % mandatory:
                        continue
                    fac = factor(c)
                    primes = {p for p,_ in fac}
                    if len(primes)<=K and not (primes & forbidden):
                        candidates.add(c)
    return sorted(candidates)

def run():
    global PRIMES
    raw = json.loads((HERE/"cover.json").read_text(encoding="utf-8"))
    max_s = max(s for node in raw for s in node["traces"])
    max_basis = max(d for node in raw for d in node["basis"])
    max_label = max(p for node in raw for p in node["fixed"])
    PRIMES = primes_up_to(max(max_s,isqrt(max_basis)+1,isqrt(max_label)+1))
    nodes = read_tree()
    candidates = possible_moduli(nodes)
    equal = {}
    excluded = []
    exact_count = 0
    for c in candidates:
        fac = factor(c)
        trace_limit = min(c, max(256, 2*isqrt(c)+1))
        witness = next((s for s in range(trace_limit) if attainable(s,fac) and not low_sum(s,c)), None)
        if witness is not None:
            excluded.append([c,witness])
        else:
            ordinary,reduced = counts(c)
            exact_count += 1
            if ordinary == 2*reduced:
                equal[c] = [ordinary,reduced]
            else:
                excluded.append([c,-1])
    classes = {str(j):[c for c in equal if len(factor(c))==j] for j in range(1,K+1)}
    return dict(cover_nodes=len(nodes),largest_trace=max_s,largest_candidate=max(candidates),
                candidates=len(candidates),full_enumerations=exact_count,classes=classes,
                equality_counts={str(c):v for c,v in equal.items()},exclusions=excluded)

if __name__ == "__main__":
    audit=run()
    require(json.loads((HERE/"verification.json").read_text(encoding="utf-8"))==audit, "saved results differ")
    print(json.dumps({k:v for k,v in audit.items() if k not in ("exclusions","equality_counts")},indent=2))
