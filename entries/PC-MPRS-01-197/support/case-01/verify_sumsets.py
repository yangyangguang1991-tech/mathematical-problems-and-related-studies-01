"""Independent reachability certificate for the higher-dimensional reduced modular sumsets."""
from argparse import ArgumentParser
from itertools import combinations_with_replacement
from math import gcd, prod
from pathlib import Path
import json


def power_roots(q, dimension):
    return {pow(x,dimension,q): x for x in range(1,q) if gcd(x,q)==1}


def expected(p,e,d,a,q,roots):
    residues=range(q)
    ball=lambda x,b,mod: (x-b)%gcd(q,mod)==0
    if p==2:
        if d>=5:
            return {s for s in residues if ball(s,d+a-1,4)}
        if d==3:
            c=roots[a]
            allowed={3%q}
            for h in range(1,(e-1)//2+1):
                allowed.update((3+t)%q for t in range(1<<(2*h),q,1<<(2*h+1)))
            return {c*s%q for s in allowed}
        A=a%16
        c=roots[(a*pow(A,-1,q))%q]
        if A%4==3:
            allowed={s for s in residues if ball(s,A+3,4)}
        elif A%8==5:
            allowed={s for s in residues if ball(s,4,8) or ball(s,A+3,16)}
        elif A==9:
            choices=[(0,8),(4,32),(28,32),(12,64),(-12,64)]
            allowed={s for s in residues if any(ball(s,b,v) for b,v in choices)}
        else:
            allowed={s for s in residues if ball(s,0,4)}
            for v in range(5,e-2,2):
                for eps in [-1,1]:
                    unit=3*eps+(0 if v==5 else 4)
                    first=(4*eps+(1<<v)*unit)%(1<<(v+3))
                    allowed.difference_update(range(first,q,1<<(v+3)))
        return {s*c%q for s in allowed}
    if p==3:
        if d>=7: return set(residues)
        if d==3:
            eps=1 if a%3==1 else -1
            if a in roots:
                c=roots[a]
                choices=[(2,3),(12,27),(3,81),(57,81)]
                return {c*s%q for s in residues if any(ball(s,b,k) for b,k in choices)}
            return {s for s in residues if ball(s,-eps,3) or ball(s,a+2*eps,9)}
        if d==4:
            if a%3==2: return {s for s in residues if s%3}
            c=roots[a]
            return {c*s%q for s in residues if ball(s,0,3) or ball(s,4,9) or ball(s,-4,9)}
        if d==5:
            c=roots[a]
            return {c*s%q for s in residues if s%3!=2 or ball(s,5,9)}
        if a%3==2: return set(residues)
        return {s for s in residues if s%3 or ball(s,a+5,9) or ball(s,-a-5,9)}
    if p==5:
        if d==3:
            c=roots[a]
            return {s for s in residues if s%5!=2*c%5}
        if d==4 and a%5==3: return {s for s in residues if s%5}
        return set(residues)
    if p==7 and d==3 and a%7 in (3,4):
        return {s for s in residues if s%7}
    return set(residues)


def bitmask(values):
    ans=0
    for v in values: ans|=1<<v
    return ans


def verify_range(p,e,last_dimension):
    q=p**e
    units=[x for x in range(1,q) if x%p]
    mask=(1<<q)-1
    word={x:1<<x for x in units}
    verified=0
    summary={}
    for d in range(2,last_dimension+1):
        nxt={x:0 for x in units}
        for x,previous in word.items():
            for y in units:
                shift=((previous<<y)&mask)|(previous>>(q-y))
                nxt[x*y%q]|=shift
        word=nxt
        if d<3: continue
        roots=power_roots(q,d)
        frequencies={}
        # For large prime powers compare each unit with a scaled class representative.
        reps={}
        for a in units:
            if p in (2,3):
                # Product cosets modulo all dth powers; a is checked against the full DP.
                key=next((A for A in reps if a*pow(A,-1,q)%q in roots),None)
            else:
                key=None
            if key is None:
                key=a
                raw=expected(p,e,d,a,q,roots)
                reps[key]=raw
            c=roots[a*pow(key,-1,q)%q]
            predicted={c*b%q for b in reps[key]}
            assert word[a]==bitmask(predicted), (p,e,d,a,word[a]^bitmask(predicted))
            size=len(predicted)
            frequencies[size]=frequencies.get(size,0)+1
            verified+=1
        summary[d]=frequencies
    return {"p":p,"e":e,"q":q,"verified_products_and_dimensions":verified,"distinct_set_size_histogram":summary}


def prime_base_table():
    out={}
    for p,last in [(3,7),(5,5),(7,4)]:
        rows={}
        for d in range(3,last+1):
            registry={}
            for xs in combinations_with_replacement(range(1,p),d):
                key=prod(xs)%p,sum(xs)%p
                registry[key]=max(registry.get(key,0),1+(len(set(xs))>1))
            rows[d]={a:{"missing":[s for s in range(p) if (a,s) not in registry],
                        "singular_only":[s for s in range(p) if registry.get((a,s))==1]}
                     for a in range(1,p)}
        out[p]=rows
    return out


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    parser.add_argument("--dyadic-through",type=int,default=10)
    args=parser.parse_args()
    rows=[]
    for p,powers,last in [(2,args.dyadic_through,5),(3,5,7),(5,3,5),(7,3,4)]:
        for e in range(1,powers+1):
            row=verify_range(p,e,last)
            print(p,e,row["verified_products_and_dimensions"],flush=True)
            rows.append(row)
    data={"method":"exact multiplicative/additive reachable-state recurrence and independent set comparison",
          "finite_field_templates":prime_base_table(),"tests":rows,
          "total_full_set_comparisons":sum(z["verified_products_and_dimensions"] for z in rows)}
    if args.out: args.out.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
