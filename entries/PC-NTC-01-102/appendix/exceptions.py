"""Construct prescribed changes in multiplicity using exact rational arithmetic."""

import argparse
from fractions import Fraction as Fr
from hashlib import sha256
import json
from math import lcm


def times(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def prod(p,q):
    out={}
    for (a,b),v in p.items():
        for (c,d),w in q.items():
            k=a+c,b+d
            out[k]=add(out.get(k,(0,0)),times(v,w))
    return {k:v for k,v in out.items() if v!=(0,0)}


def order(table,m):
    weights=[(a,b*m) for a,b in table]
    current=list(table.values())
    for q in range(len(current)):
        if (sum(c for c,d in current),sum(d for c,d in current))!=(0,0):
            return q
        current=[times(c,w) for c,w in zip(current,weights)]
    raise AssertionError("distinct-exponent Vandermonde bound")


def make(mode, vals, show=False):
    vals=list(map(Fr,vals))
    if len(set(vals))!=len(vals) or any(x==0 for x in vals):
        raise ValueError("nonzero distinct rational inputs required")
    if mode=="integer" and any(x<0 for x in vals):
        raise ValueError("integer-coefficient example uses positive rationals")
    table={(0,0):(1,0)}
    scales=[]
    sum_p=0
    common_denom=lcm(*(r.denominator for r in vals)) if vals else 1
    for j,r in enumerate(vals):
        if mode=="gaussian":
            s=3**j
            # A positive scalar clears denominators while preserving root orders.
            n,q=r.numerator,r.denominator
            block={(0,0):(-q,n),(s,s):(2*q,0),(2*s,0):(-q,-n)}
            scales.append([s,s])
        else:
            n,q=r.numerator,r.denominator
            factor=common_denom*(4*sum_p//(n*common_denom)+1)
            p,q=n*factor,q*factor
            assert p>4*sum_p and Fr(p,q)==r
            sum_p+=p
            block={(-2*p,2*q):(1,0),(-p,q):(-2,0),(0,0):(2,0),(p,q):(-2,0),(2*p,2*q):(1,0)}
            scales.append([p,q])
        table=prod(table,block)
    d=len(vals)
    assert len(table)==len({a for a,b in table})==(3 if mode=="gaussian" else 5)**d
    exception=set(vals)
    if mode=="integer":
        exception|={-x for x in vals}
        assert all(im==0 for re,im in table.values())
        assert all((m*b).denominator==1 for m in exception for a,b in table)
    base=d if mode=="gaussian" else 2*d
    regular=max(map(abs,vals),default=Fr(0))+1
    samples={str(m):order(table,m) for m in sorted(exception|{Fr(0),regular,-regular})}
    assert all(o==base+(Fr(m) in exception) for m,o in samples.items())
    rows=[[a,b,c,d] for (a,b),(c,d) in sorted(table.items())]
    res={"coefficient_type":mode,"inputs":list(map(str,vals)),"scales":scales,"terms":len(rows),
         "sha256_of_coefficient_table":sha256(json.dumps(rows,separators=(",",":")).encode("ascii")).hexdigest(),
         "baseline_order":base,"exceptional_real_frequencies":list(map(str,sorted(exception))),
         "sample_exact_orders":samples}
    if show:
        res["terms_a_b_real_imag"]=rows
    return res


if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--mode",choices=("integer","gaussian"))
    cli.add_argument("--values",help="comma-separated rational numbers")
    cli.add_argument("--show-terms",action="store_true")
    args=cli.parse_args()
    if (args.mode is None)!=(args.values is None):
        cli.error("supply --mode and --values together")
    groups=[(args.mode,[v for v in args.values.split(",") if v])] if args.mode else [
        ("gaussian",["-2","1","3"]), ("integer",["1","2/3","7/2"])]
    print(json.dumps([make(k,v,args.show_terms) for k,v in groups],indent=2))
