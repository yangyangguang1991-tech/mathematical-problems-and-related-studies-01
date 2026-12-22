"""Certify finite congruence densities for Aassila's question with integer arithmetic."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm, prod
import hashlib
import json


SCALE = 1 << 112


def prime_table(limit):
    table = bytearray([1]) * (limit + 1)
    table[0:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if table[p]:
            table[p*p::p] = bytes(len(table[p*p::p]))
    return table


def divisors(factors):
    return [prod(p**j for (p, _), j in zip(factors, js))
            for js in product(*(range(e+1) for _, e in factors))]


def certified_prime(q, base_factors):
    """Lucas criterion with the known complete factorization of q-1."""
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]:
        if q % p == 0:
            return q == p
    remaining = {p for p, _ in base_factors if (q-1) % p == 0}
    for a in range(2, min(q, 512)):
        if pow(a, q-1, q) != 1:
            return False
        remaining = {p for p in remaining if gcd(pow(a, (q-1)//p, q)-1, q) != 1}
        if not remaining:
            return True
    # A prime that needs a larger Lucas witness may occur in principle.
    return all(q % p for p in range(3, isqrt(q) + 1, 2))


def divide_up(value, divisor):
    return -(-value // divisor)


def decimal_enclosure(lo, hi, places=14):
    decimal_scale = 10**places
    def display(num):
        return str(num // decimal_scale) + "." + str(num % decimal_scale).zfill(places)
    return [display(lo*decimal_scale // SCALE), display(divide_up(hi*decimal_scale, SCALE))]


def small_exact(M, Q):
    # Independent from the graded-class code below: explicit unit populations.
    density = Fraction(0)
    for r in range(0, M, 2):
        exterior = 1
        for q in Q:
            assert M % (q-1) == 0
            if r % (q-1):
                continue
            if M % q:
                exterior *= q
            elif (r+1) % q:
                break
        else:
            density += Fraction(1, exterior)
    return density / M


def grouped_base(factors, specified=None, exact=False, population=None):
    M = prod(p**e for p, e in factors)
    ds = divisors(factors)
    factor_primes = {p for p, _ in factors}
    assert len(ds) == len(set(ds)) and 2 in factor_primes
    assert all(p >= 2 and all(p % j for j in range(2, isqrt(p)+1)) for p in factor_primes)
    Q = ({d+1 for d in ds if d % 2 == 0 and certified_prime(d+1, factors)}
         if specified is None else set(specified))
    assert all(q % 2 and M % (q-1) == 0 for q in Q)
    zero_classes = 0
    lower = upper = 0
    exact_total = Fraction(0)
    # Multiplicative divisor zeta transform. At index g, denominators will
    # acquire the product of the penalties initially assigned at q-1 | g.
    denominator = {g: 1 for g in ds}
    for q in Q:
        denominator[q-1] *= (q-1 if M % q == 0 else q)
    ds.sort()
    for p, _ in factors:
        for g in ds:
            if g % p == 0:
                denominator[g] *= denominator[g//p]
    impossible = [q*(q-1) for q in Q & factor_primes]
    for g in ds:
        if g % 2 or any(g % p == 0 for p in impossible):
            zero_classes += 1
            continue
        quotient = M//g
        phi = quotient
        for p in factor_primes:
            if quotient % p == 0:
                phi = phi//p * (p-1)
        den = M * denominator[g]
        if population is not None:
            population[g] = (phi, den)
        scaled = SCALE * phi
        lower += scaled//den
        upper += divide_up(scaled, den)
        if exact:
            exact_total += Fraction(phi, den)
    row = {"factorization": factors, "M": M, "divisor_classes": len(ds),
           "zero_classes_including_odd": zero_classes, "Q_count": len(Q),
           "Q_max": max(Q), "Q_hash": hashlib.sha256(",".join(map(str,sorted(Q))).encode()).hexdigest(),
           "lower_scaled": lower, "upper_scaled": upper, "decimal": decimal_enclosure(lower, upper)}
    if exact:
        assert lower*exact_total.denominator <= SCALE*exact_total.numerator <= upper*exact_total.denominator
        row["exact"] = str(exact_total)
    return row, Q | factor_primes


def attach_stars(base, population, Q, primes, max_r, secondary_cap):
    """Condition on g to allow a cluster of target primes for the same fresh r."""
    internal = {p for p, _ in base["factorization"]}
    used = internal | {3}
    coefficients = (2, 4, 8, 10, 14, 16, 20, 22, 26, 28)
    assert all(base["M"] % a == 0 for a in coefficients)
    stars = {}
    for r in range(3, max_r + 1, 2):
        q = 2*r+1
        if primes[r] and primes[q] and r not in used and q not in used:
            used.update((r, q))
            stars[r] = [(2, q)]
    for r in range(3, secondary_cap+1, 2):
        if not primes[r] or (r in used and r not in stars):
            continue
        for a in coefficients[1:]:
            q = a*r+1
            if primes[q] and q not in used:
                used.update((r,q))
                stars.setdefault(r, []).append((a,q))
    result = evaluate_stars(base, population, Q, coefficients, stars)
    result.update({"primary_r_max":max_r,"secondary_r_max":secondary_cap})
    return result


def evaluate_stars(base, population, Q, coefficients, stars):
    internal = {p for p, _ in base["factorization"]}
    centers = set(stars)
    leaves = [q for pairs in stars.values() for _,q in pairs]
    assert len(set(leaves)) == len(leaves)
    assert not centers.intersection(leaves) and not internal.intersection(centers)
    assert not set(leaves).intersection(Q | internal)
    by_signature = {}
    for g in population:
        signature = tuple(a for a in coefficients if g % a == 0)
        by_signature.setdefault(signature, []).append(g)
    total_lo = total_hi = 0
    for signature, gs in by_signature.items():
        lo = hi = SCALE
        corrections = []
        for r,pairs in stars.items():
            P = prod(q for a,q in pairs if a in signature)
            if P == 1:
                continue
            weight_num = (r-1)*P+1
            weight_den = r*P
            lo = lo*weight_num//weight_den
            hi = divide_up(hi*weight_num, weight_den)
            if r in Q:
                corrections.append((r-1, weight_den, weight_num))
        for g in gs:
            num, den = population[g]
            for trigger, a, b in corrections:
                if g % trigger == 0:
                    num *= a
                    den *= b
            total_lo += lo*num//den
            total_hi += divide_up(hi*num,den)
    signature = ",".join(f"{r}/{a}/{q}" for r in sorted(stars) for a,q in sorted(stars[r])).encode()
    return {"coefficients":coefficients,
            "centers":len(centers),"leaves":len(leaves),"class_signatures":len(by_signature),
            "final_scaled":[total_lo,total_hi],"decimal":decimal_enclosure(total_lo,total_hi),
            "stars_hash":hashlib.sha256(signature).hexdigest()}


def main():
    Q = [3,5,7,11,13,17]
    M = 240
    small, _ = grouped_base([(2,4),(3,1),(5,1)], Q, exact=True)
    period = lcm(*(q*(q-1) for q in Q))
    surviving = sum(all(n % (q-1) or (n+1) % q == 0 for q in Q)
                    for n in range(0,period,2))
    check = Fraction(surviving,period)
    assert str(check) == small["exact"] and check == small_exact(M, Q)
    small["direct_period"] = period
    small["direct_survivors"] = surviving
    population = {}
    star_base, _ = grouped_base([(2,3)], exact=True, population=population)
    small_stars = {5:[(2,11),(8,41)], 7:[(4,29)]}
    star_check = evaluate_stars(star_base,population,{3,5},(2,4,8),small_stars)
    full_q = [3,5,11,29,41]
    star_period = lcm(*(q*(q-1) for q in full_q))
    survivors = sum(all(n % (q-1) or (n+1) % q == 0 for q in full_q)
                    for n in range(0,star_period,2))
    exact_stars = Fraction(survivors,star_period)
    assert exact_stars == small_exact(8*5*7, full_q)
    lo, hi = star_check["final_scaled"]
    assert lo <= SCALE*exact_stars <= hi
    star_check.update({"full_period":star_period,"survivors":survivors,"exact":str(exact_stars)})
    factors=[(2,6),(5,2),(7,2),(11,2),(13,1),(17,1),(19,1),(23,1),(29,1),(31,1),(37,1),(41,1)]
    population={}
    base,occupied=grouped_base(factors,population=population)
    all_q={d+1 for d in divisors(factors) if d%2==0 and d+1 in occupied}
    assert len(all_q)==base["Q_count"]
    prime=prime_table(12000001)
    stars=attach_stars(base,population,all_q,prime,3000000,200000)
    lo,hi=stars["final_scaled"]
    assert hi==258953266853643055375468217937438
    assert 20*hi<SCALE
    # The old centers are at most 3 million, and their targets are
    # at most 6000001. Discard every larger center with a possible overlap.
    extra=0
    for r in range(3000001,6000001,2):
        q=2*r+1
        if not prime[r] or not prime[q] or r in occupied or q in occupied:
            continue
        if prime[(r-1)//2]:
            continue
        # All secondary targets have the form a*s+1 for these coefficients.
        if any((r-1)%a==0 and (r-1)//a<=200000 and prime[(r-1)//a]
               for a in stars["coefficients"][1:]):
            continue
        extra+=1
        lo=lo*(q-2)//q
        hi=divide_up(hi*(q-2),q)
    assert extra>0
    print("Additional independent pairs",extra)
    print("Finite interval",lo,hi,"over",SCALE)
    print("Outward rounding",decimal_enclosure(lo,hi))
    return {"base":base,"families":stars,"small_exact":str(check),"small_family":str(exact_stars)}

if __name__=="__main__":
    result=main()
    print("Certified base primes",result["base"]["Q_count"])
    print("Centers and targets",result["families"]["centers"],result["families"]["leaves"])
    print("Small checks",result["small_exact"],result["small_family"])
