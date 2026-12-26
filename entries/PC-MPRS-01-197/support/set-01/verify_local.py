"""Independent cardinality checks for signed sums with prescribed unit product.
Uses a dyadic quadratic lifting tree, and exact finite product/sum convolutions.
Python 3.10+; no packages.  All congruence classes are least nonnegative.
"""
import json
from itertools import combinations_with_replacement
from math import gcd, prod
from pathlib import Path
import sys


def dyadic_four_tree(a, e):
    q = 1 << e
    balls = set()
    live = [(1, 1)]
    while live:
        h, c = live.pop()
        centre = (3*c + a*pow(c**3, -1, q)) % q
        if 2*h >= e:
            balls.add((e, centre))
            continue
        assert (a-c**4) % (1 << h) == 0
        if (a-c**4) % (1 << (h+1)):
            balls.add((2*h, centre % (1 << (2*h))))
            continue
        exponent = 2*h+1
        balls.add((exponent, (centre + (1 << (2*h))) % (1 << exponent)))
        live.extend([(h+1, c), (h+1, c+(1 << h))])
    minimal = {}
    for h, c in sorted(balls):
        if all(c % (1 << k) not in values for k, values in minimal.items()):
            minimal.setdefault(h, set()).add(c)
    return sum(len(values)*(1 << (e-h)) for h, values in minimal.items())


def local_count(p, e, d, a):
    q = p**e
    if p == 2:
        if e == 1:
            return 1
        if d == 3:
            return 1+sum(1 << (e-2*h-1) for h in range(1,(e-1)//2+1))
        if d >= 5 or a % 4 == 3:
            return q//4
        if a % 8 == 5:
            return q//4 if e < 4 else 3*(q//16)
        if a % 16 == 9:
            return q//4 if e < 6 else 7*(q//32)
        return q//4-sum(2*(1 << (e-v-3)) for v in range(5,e-2,2))
    if p == 3:
        if d == 3:
            if e == 1:
                return 2
            if a % 9 not in (1,8):
                return 4*(q//9)
            if e == 2:
                return 4
            return 11 if e == 3 else 32*(q//81)
        if d == 4:
            if a % 3 == 2:
                return 2*(q//3)
            return 3 if e == 1 else 5*(q//9)
        if d == 5:
            return 3 if e == 1 else 7*(q//9)
        if d == 6 and a % 3 == 1:
            if e == 1:
                return 3
            return (7 if a % 9 == 4 else 8)*(q//9)
        return q
    if p == 5 and (d == 3 or (d == 4 and a % 5 == 3)):
        return 4*(q//5)
    if p == 7 and d == 3 and a % 7 in (3,4):
        return 6*(q//7)
    return q


def count_signed(n, d, m, a):
    assert d >= 3 and 0 <= m <= d and gcd(a,n) == 1 and n >= 1
    product = a if (d-m) % 2 == 0 else -a
    remaining = n
    answer = 1
    p = 2
    while p*p <= remaining:
        e = 0
        while remaining % p == 0:
            remaining //= p
            e += 1
        if e:
            answer *= local_count(p, e, d, product)
        p = 3 if p == 2 else p+2
    if remaining > 1:
        answer *= local_count(remaining,1,d,product)
    return answer


def prime_templates(p, d):
    classes = {}
    for xs in combinations_with_replacement(range(1,p),d):
        key = prod(xs)%p, sum(xs)%p
        classes[key] = max(classes.get(key,0),1+int(xs[0] != xs[-1]))
    return {a:{"missing":[s for s in range(p) if (a,s) not in classes],
               "singular_only":[s for s in range(p) if classes.get((a,s)) == 1]}
            for a in range(1,p)}


def brute_composite(n):
    units = [i for i in range(n) if gcd(i,n)==1]
    mask = (1 << n)-1
    values = {i:1 << i for i in units}
    checks = 0
    for d in range(2,9):
        reached = {i:0 for i in units}
        for a, word in values.items():
            for x in units:
                reached[(a*x)%n] |= ((word << x) & mask) | (word >> (n-x))
        values = reached
        if d >= 3:
            for m in range(d+1):
                for a in units:
                    A = (-a if (d-m)%2 else a)%n
                    assert values[A].bit_count()==count_signed(n,d,m,a), (n,d,m,a)
                    checks += 1
    return checks


def two_dimensional(q,a):
    u = range(1,q)
    return len({(x+a*pow(x,-1,q))%q for x in u if gcd(x,q)==1})


def reduced_checks():
    from fractions import Fraction
    from math import isqrt
    first = None
    checked = 0
    for n in range(2,601):
        c = Fraction(two_dimensional(n,1),two_dimensional(n,-1))
        prime = lambda x: x>=2 and all(x%j for j in range(2,isqrt(x)+1))
        if c == 1 and any(n%p==0 and prime(p) for p in range(3,n+1,4)) and first is None:
            first=n
        if n%2 and all(n%p for p in range(3,n+1,4) if prime(p)):
            assert two_dimensional(n,-4)==two_dimensional(n,4)
            checked += 1
    assert first==192
    return {"first_equality_with_prime_3_mod_4":first,
            "negative_four_eligible_moduli_through_600":checked,
            "192_reduced_sizes":[two_dimensional(192,1),two_dimensional(192,-1)]}


def verify():
    ranges = {3:7,5:5,7:4}
    templates = {p:{d:prime_templates(p,d) for d in range(3,last+1)}
                 for p,last in ranges.items()}
    deep = 0
    for e in range(1,201):
        for a in range(1,16,2):
            assert dyadic_four_tree(a,e)==local_count(2,e,4,a),(e,a)
            deep += 1
    for e in range(1,10):
        for a in range(1,1 << e,2):
            assert dyadic_four_tree(a,e)==local_count(2,e,4,a)
            deep += 1
    checks=sum(brute_composite(q) for q in range(1,151))
    return {"prime_templates":templates,"dyadic_four_tree_comparisons":deep,
            "signed_sum_comparisons_all_moduli_1_to_150_dimensions_3_to_8":checks,
            "reduced":reduced_checks()}


if __name__=="__main__":
    record=verify()
    out=Path(__file__).with_name("local_receipt.json")
    data=json.dumps(record,indent=2)+"\n"
    if "--write" in sys.argv:
        out.write_text(data,encoding="ascii")
    else:
        assert json.loads(out.read_text(encoding="ascii"))==json.loads(data)
    print({k:v for k,v in record.items() if k!="prime_templates"})
