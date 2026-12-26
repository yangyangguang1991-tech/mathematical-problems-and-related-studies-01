"""Exact finite periodic densities and direct counts of Aassila's universal exponents."""
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt
import json

def primes_upto(limit):
    flags = bytearray(b"\x01")*(limit+1)
    flags[0:2] = bytes(2)
    for q in range(2,isqrt(limit)+1):
        if flags[q]:
            flags[q*q::q]=bytes((limit-q*q)//q+1)
    return [n for n in range(2,limit+1) if flags[n]]

def intersection(a, m, b, d):
    g = gcd(m, d)
    if (b-a) % g: return None
    modulus = m*(d//g)
    jump = ((b-a)//g * pow(m//g,-1,d//g)) % (d//g)
    return (a+m*jump)%modulus, modulus

def periodic_densities(y):
    # A signed list of residue classes represents the finite sieve's indicator.
    states = {(0,2):1}
    rows = []
    for q in primes_upto(y)[1:]:
        new = defaultdict(int, states)
        for (a,m), sign in states.items():
            for b,d,multiplier in [(0,q-1,-1),(q-1,q*(q-1),1)]:
                congruence = intersection(a,m,b,d)
                if congruence is not None:
                    new[congruence] += multiplier*sign
        states = {key:value for key,value in new.items() if value}
        density = sum((Fraction(c,m) for (_,m),c in states.items()), Fraction())
        rows.append([q,density.numerator,density.denominator,len(states)])
    return rows

def finite_sieve(maximum, cutoffs):
    good = bytearray(maximum+1)
    good[1::2]=b"\x01"*((maximum+1)//2)
    for q in primes_upto(maximum)[1:]:
        # m=1 is universal by definition; for m>=3 test m-1.
        for m in range(q, maximum+1, q-1):
            if m%q: good[m]=0
    return {"counts":[[x,sum(good[0:x+1])] for x in cutoffs],
            "first_terms":[n for n in range(1,min(1200,maximum)+1) if good[n]][:24]}

def main():
    rows = periodic_densities(37)
    # Independent enumeration of one exact period for the first five primes.
    from math import lcm
    for q,a,b,_ in rows[:5]:
        odds=primes_upto(q)[1:]
        period=lcm(2,*(p*(p-1) for p in odds))
        direct=sum(all(n%(p-1) or (n+1)%p==0 for p in odds) for n in range(0,period,2))
        if Fraction(direct,period) != Fraction(a,b): raise ValueError("period check failed")
    cutoffs=[100,1000,10000,100000,1000000]
    out=finite_sieve(cutoffs[-1],cutoffs)
    out["periodic_upper_densities"]=rows
    return out
if __name__ == "__main__":
    print(json.dumps(main(),indent=2))

