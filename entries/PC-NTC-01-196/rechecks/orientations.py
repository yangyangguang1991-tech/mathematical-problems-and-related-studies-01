"""Offline exact checks for the modular-hyperbola coordinate-sum paper."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import comb, gcd, prod


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def prime_powers(q):
    parts = []
    rest = q
    p = 2
    while p * p <= rest:
        power = 1
        while rest % p == 0:
            power *= p
            rest //= p
        if power > 1:
            parts.append(power)
        p += 1
    if rest > 1:
        parts.append(rest)
    return parts


def local_fibers(q, a):
    fibers = defaultdict(list)
    for x in range(1, q):
        if gcd(x, q) == 1:
            y = (a * pow(x, -1, q)) % q
            fibers[(x+y) % q].append((x, y))
    return fibers


def small_crt(max_q=120):
    total_units = total_traces = total_pairs = 0
    for q in range(2, max_q+1):
        factors = prime_powers(q)
        weights = [(q//n) * pow(q//n, -1, n) for n in factors]
        for a in range(1, q):
            if gcd(a, q) != 1:
                continue
            total_units += 1
            full = local_fibers(q, a)
            parts = [local_fibers(n, a % n) for n in factors]
            check(len(full) == prod(map(len, parts)), "CRT cardinality")
            local_avg = prod(sum(F(1,len(xs)) for xs in r.values())/len(r) for r in parts)
            check(local_avg == sum(F(1,len(xs)) for xs in full.values())/len(full), 'mean reciprocal')
            sums = set()
            only_one = 0
            for local_traces in product(*(entry.keys() for entry in parts)):
                t = sum(w * v for w, v in zip(weights, local_traces)) % q
                rebuilt = set()
                carries = set()
                root_sets = [entry[t_i] for entry, t_i in zip(parts, local_traces)]
                for oriented in product(*root_sets):
                    x = sum(w * pair[0] for w, pair in zip(weights, oriented)) % q
                    y = sum(w * pair[1] for w, pair in zip(weights, oriented)) % q
                    check(x != t and 0 < x < q and 0 < y < q, "unit endpoints")
                    carry = int(x > t)
                    check(x+y == t+carry*q, "ordinary lift")
                    rebuilt.add((x, y))
                    carries.add(carry)
                    sums.add(x+y)
                check(rebuilt == set(full[t]), "reconstructed trace fiber")
                total_pairs += len(rebuilt)
                only_one += len(carries) == 1
            check(only_one == 2 * len(full)-len(sums), "deficit count")
            diffs = {x-y for pairs in full.values() for x, y in pairs}
            reflected = {x+y-q for pairs in local_fibers(q, -a).values() for x, y in pairs}
            check(diffs == reflected, "difference reflection")
            abs_size = len({abs(d) for d in diffs})
            check(2*abs_size == len(diffs) + (0 in diffs), "unsigned differences")
            total_traces += len(full)
    return dict(through_q=max_q, all_unit_cases=total_units, trace_fibers=total_traces,
                oriented_pairs=total_pairs)


def ordinary_examples():
    factorizations = [(503, 509), (101, 103), (13**2, 17**2),
                      (37, 41, 43), (83, 89, 97), (17, 19, 23, 29), (23, 29, 31, 37)]
    rows = []
    for factors in factorizations:
        q = prod(factors)
        parameters = [a for a in (1, 2) if gcd(a, q) == 1]
        ordinary = {a: bytearray(2*q) for a in parameters}
        trace = {a: bytearray(q) for a in parameters}
        for x in range(1, q):
            if gcd(x, q) != 1:
                continue
            inverse = pow(x, -1, q)
            for a in parameters:
                total = x + (a*inverse) % q
                ordinary[a][total] = 1
                trace[a][total % q] = 1
        for a in parameters:
            b, s = sum(trace[a]), sum(ordinary[a])
            local_sizes = [len(local_fibers(n, a % n)) for n in factors]
            check(b == prod(local_sizes), "ordinary example CRT projection")
            if (q,a) == (256027,1):
                assert (b,s,2*b-s) == (64260,85496,43024)
            rows.append(dict(factors=list(factors), q=q, a=a, B=b, S=s, D=2*b-s,
                             exact_ratio_S_over_q=str(F(s, q))))
    return rows


def pos(x):
    return max(F(0), x)


def profile(k, t):
    if k == 1:
        return t
    if k == 2:
        return t*t
    if k == 3:
        return (2*t**3+pos(2*t-1)**3)/3
    if k == 4:
        return (t**4 + pos(2*t-1)**4 + pos(3*t-2)**4)/3
    raise ValueError(k)


def simplex_four(t):
    b = 1-t
    coordinates = [(2, F(1, 2)), (1, F(1)), (1, F(1))]
    value = sum(mult**2 * scale**2 * pos(1-b/scale)**4/6
                for mult, scale in coordinates)
    for (mult, alpha), (other, beta) in combinations(coordinates, 2):
        value += 2*mult*other*alpha*beta * pos(1-b/alpha-b/beta)**4/12
    return value


def constants():
    for j in range(129):
        t = F(j, 128)
        check(simplex_four(t) == profile(4, t), "simplex formula")
    # Five-node closed Newton-Cotes on each polynomial piece (exact to degree 5).
    weights = [F(w, 90) for w in (7, 32, 12, 32, 7)]
    knots = [F(0), F(1, 2), F(2, 3), F(1)]
    values = []
    for k in range(1, 5):
        area = F(0)
        for lo, hi in zip(knots, knots[1:]):
            area += (hi-lo)*sum(w*profile(k, lo+(hi-lo)*j/4) for j, w in enumerate(weights))
        values.append(2*area)
    check(values == [1, F(2, 3), F(5, 12), F(11, 45)], "integrated constants")
    return {"C_k": list(map(str, values)), "S_over_q": [str((2-c)/2**k)
            for k, c in enumerate(values, start=1)], "simplex_identity_rationals": 129}


def finite_gap_model(k, denominator):
    total = 0
    for steps in product(range(denominator), repeat=k-1):
        points = [0]
        for step in steps:
            points += [(x+step) % denominator for x in points]
        points.sort()
        gaps = [b-a for a, b in zip(points, points[1:])] + [denominator+points[0]-points[-1]]
        total += sum(d*d for d in gaps)
    return str(F(total, denominator**(k+1)))


def count_parallelograms():
    values = []
    for dim in range(1, 9):
        codes = [sum(digit * 3**j for j, digit in enumerate(bits))
                 for bits in product((0, 1), repeat=dim)]
        # Ternary digits encode the coordinatewise sum of two binary vertices.
        sums = Counter(x+y for x, y in combinations(codes, 2))
        actual = sum(comb(count, 2) for count in sums.values())
        check(8*actual == 6**dim-2*4**dim+2**dim, "distinct affine four-tuples")
        values.append(actual)
    return values


def local_weights():
    checks = 0
    max_tv = F(0)
    for p, max_e in ((5, 3), (7, 2), (11, 2), (13, 2), (17, 1)):
        for e in range(1, max_e+1):
            n = p**e
            for a in range(1, n):
                if a % p == 0:
                    continue
                data = local_fibers(n, a)
                b = len(data)
                check((p-3)*n <= 2*p*b <= (p+1)*n, "local size")
                for t, pairs in data.items():
                    if (t*t-4*a) % p:
                        check(len(pairs) == 2, "simple prime-power trace")
                phi = (p-1)*n//p
                tv = sum(abs(F(len(roots), phi)-F(1, b)) for roots in data.values())/2
                check(tv <= F(2, p-1)+F(4, p-3), "two sampling laws")
                max_tv = max(max_tv, tv)
                checks += 1
    return {"cases": checks, "largest_TV_in_sample": str(max_tv)}



def orientation(q, a, powers):
    # Compare compression of directions with the full set of ordered pairs.
    full = local_fibers(q,a)
    assert prod(p**e for p,e in powers)==q
    parts = [(p,e,p**e,local_fibers(p**e,a)) for p,e in powers]
    local_avg = prod(sum(F(1,len(xs)) for xs in r.values())/len(r) for _,_,_,r in parts)
    assert local_avg == sum(F(1,len(xs)) for xs in full.values())/len(full)
    zeros = misses = singles = 0
    for t, pairs in full.items():
        G = 1
        choices = []
        for p,e,n,part in parts:
            x,y = part[t%n][0]
            g = gcd(n,x-y)
            if g*g>=n:
                g = p**(e//2)
                xs = [x]
            else:
                xs = [x,y]
                assert (x-y)%g==0 and gcd((x-y)//g,p)==1
            assert len(part[t%n]) == g*len(xs)
            G *= g
            choices.append([z*(q//n)*pow(q//n,-1,n) for z in xs])
        all_points = {G*sum(row)%q for row in product(*choices)}
        assert len(all_points)*G == len(pairs)
        assert all_points == {G*x%q for x,y in pairs}
        for i,local in enumerate(choices):
            if len(local)==2:
                choices[i] = local[:1]
                break
        first = {G*sum(row)%q for row in product(*choices)}
        assert all_points == first | {(G*t-x)%q for x in first}
        missing = G*t<q and min(first)>=G*t
        assert missing == all(x+y>t for x,y in pairs)
        singles += len({x+y for x,y in pairs})==1
        zeros += t==0
        misses += missing
    assert singles==2*misses-zeros
    return [q,a,len(full),zeros,misses,singles,str(4*local_avg)]


def main():
    families = [[(2,1)],[(2,7),(3,4)],[(2,8),(5,3)],[(3,2),(5,2),(7,2)],
                [(2,3),(3,2),(5,1),(7,1),(11,1)],[(2,1),(3,1),(5,1),(7,1),(11,1),(13,1)],
                [(5,1),(7,1),(11,1),(13,1),(17,1)]]
    directions = []
    for family in families:
        q = prod(p**e for p,e in family)
        for a in [1,-1,5,11,23]:
            if gcd(q,a)==1:
                directions.append(orientation(q,a,family))
    print(json.dumps(dict(small=small_crt(), constants=constants(), local=local_weights(),
                          examples=ordinary_examples(), fields=['q','a','B','zero','no_low','D','four_times_mean'],
                          directions=directions),indent=2))


if __name__=='__main__':
    main()
