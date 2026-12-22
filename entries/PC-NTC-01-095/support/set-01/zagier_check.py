"""Exact checks for the two Zagier reduced-form divisor sums.

The form enumeration uses (A+C, A-C, B-A-C), independently of the divisor
formula. It includes square D to check the explicit zero-boundary correction.
"""
from collections import Counter
from math import gcd, isqrt
import json


def sieve_tau(n):
    result=[0]*(n+1)
    for factor in range(1,n+1):
        for multiple in range(factor,n+1,factor):
            result[multiple]+=1
    return result


def direct_forms(bound):
    total=Counter()
    primitive=Counter()
    for gap in range(1,isqrt(bound)+1):
        for sm in range(2,(bound-gap*gap)//(2*gap)+1):
            for a in range(1,sm):
                c=sm-a
                d=(a-c)**2+2*gap*sm+gap*gap
                if d<=bound:
                    b=gap+sm
                    total[d]+=1
                    if gcd(gcd(a,b),c)==1:
                        primitive[d]+=1
    return total,primitive


def divisor_pair_formula(d,tau):
    if d<=0 or d%4 not in (0,1):
        return 0
    radius=isqrt(d-1)
    aggregate=sum(tau[(d-u*u)//4] for u in range(-radius,radius+1)
                  if (d-u*u)%4==0)
    r=isqrt(d)
    correction=r-1 if r*r==d else 0
    assert (aggregate-correction)%2==0
    return (aggregate-correction)//2


def restricted(n):
    result=0
    for k in range(1,n):
        m=k*(n-k)-1
        result+=sum(m%a==0 for a in range(1,k))
    return result


def trace_cells(limit,tau):
    """Generate all mixed L/R words, independently of the factor-pair computation."""
    words=[]
    for k in range(1,limit-1):
        words.extend([(1,1,k,k+1),(k+1,k,1,1)])
    by_word=Counter()
    while words:
        a,b,c,d=words.pop()
        n=a+d
        assert a*d-b*c==1
        m=(a+b)//(c+d)
        assert m==(a-1)//c
        by_word[n,m]+=1
        if n+b<=limit:
            words.append((a+b,b,c+d,d))
        if n+c<=limit:
            words.append((a,a+b,c,c+d))
    by_divisor=Counter()
    for n in range(3,limit+1):
        for a in range(1,n):
            product=a*(n-a)-1
            for c in range(1,isqrt(product)+1):
                if product%c:
                    continue
                by_divisor[n,(a-1)//c]+=1
                if c*c!=product:
                    by_divisor[n,(a-1)//(product//c)]+=1
        half=divisor_pair_formula(n*n-4,tau)
        row=[by_word[n,m] for m in range(n)]
        assert row[0]==half and sum(row)==2*half and row[-2:]==[1,0]
    assert by_word==by_divisor
    assert [[by_word[n,m] for m in range(n-1)] for n in range(3,7)]==[
        [1,1],[3,2,1],[4,2,1,1],[7,3,2,1,1]]
    return {"all_trace_rows_from_3_through":limit,"distinct_mixed_words":sum(by_word.values()),
            "word_rows_equal_divisor_rows":True,"row_sums_and_first_columns_equalities":True,
            "trace_2_definition":"column zero is infinite; each positive-index column contains one matrix"}


def run():
    bound=4096
    ns=250
    tau=sieve_tau(max(bound//4,ns*ns//4+1))
    raw,primitive=direct_forms(bound)
    for d in range(1,bound+1):
        assert raw[d]==divisor_pair_formula(d,tau)
    for n in range(3,ns+1):
        terms=sum(tau[k*(n-k)-1] for k in range(1,n))
        assert terms==2*divisor_pair_formula(n*n-4,tau)==2*restricted(n)
    for n in range(1,ns+1):
        terms=sum(tau[k*(n-k)+1] for k in range(n+1))
        assert terms==2*divisor_pair_formula(n*n+4,tau)
    assert (raw[20],primitive[20])==(5,4)
    minus=[divisor_pair_formula(n*n-4,tau) for n in range(1,13)]
    plus=[divisor_pair_formula(n*n+4,tau) for n in range(1,13)]
    assert plus==[1,2,3,5,5,10,7,13,14,16,12,31]
    assert minus[:4]==[0,0,1,3]
    return {"direct_all_D_through":bound,"admissible_nonsquare_D":sum(1 for d in range(1,bound+1)
            if d%4 in (0,1) and isqrt(d)**2!=d),"positive_squares_checked":isqrt(bound),
            "integer_triples_enumerated_with_D_at_most_bound":sum(raw.values()),
            "trace_identity_and_1998_restricted_divisor_formula_through_n":ns,
            "A257007_first_twelve":minus,"A257008_first_twelve":plus,
            "D20_all_vs_primitive":[raw[20],primitive[20]],"trace_triangle":trace_cells(100,tau)}


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
