"""A direct proof certificate in the rational numbers, without dependencies."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import lcm
from pathlib import Path
import json
import sys

SEEDS = ("1/4","3/10","1/3","5/14","3/8","8/21","5/9","4/7",
         "3/5","5/8","9/14","5/7","7/9","4/5","20/21")

def certificate():
    T = set(map(F,SEEDS))
    V = T | {1/t for t in T}
    B = V | {-v for v in V}
    A = B | {F(2)}
    assert B == {-b for b in B} == {1/b for b in B}
    assert len(A)==61 and 0 not in A and 2 not in B
    add, multiply = {}, {}
    for u,v in combinations_with_replacement(sorted(B),2):
        add.setdefault(u+v,(u,v))
        multiply.setdefault(u*v,(u,v))
    assert 4 not in add and 4 not in multiply
    rows=[]
    for b in sorted(B):
        u,v=add[2+b]
        s,t=multiply[2*b]
        assert all(z in B for z in (u,v,s,t)) and 2+b==u+v and 2*b==s*t
        rows.append([str(z) for z in (b,u,v,s,t)])
    sums={x+y for x in A for y in A}
    differences={x-y for x in A for y in A}
    products={x*y for x in A for y in A}
    quotients={x/y for x in A for y in A}
    assert sums==differences|{F(4)} and differences==set(add)
    assert products==quotients|{F(4)} and quotients==set(multiply)
    den=lcm(*(v.denominator for v in A))
    counts=list(map(len,(sums,differences,products,quotients)))
    assert counts==[1300,1299,667,666] and den==2520
    return dict(seeds=SEEDS,scale=den,integer_set=sorted(int(den*x) for x in A),
                four_counts=counts,columns=["b","u","v","s","t"],identities=rows)

if __name__=="__main__":
    cert=certificate()
    dest=Path(__file__).with_name("witness.json")
    if sys.argv[1:]==["--save"]:
        dest.write_text(json.dumps(cert,indent=2)+"\n",encoding="utf-8")
    else:
        assert json.loads(dest.read_text(encoding="utf-8"))==json.loads(json.dumps(cert))
    print("Signed integer witness:",len(cert["integer_set"]),"elements;",cert["four_counts"])
