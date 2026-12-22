"""Short, exact checks for the initial odd products, the first gap and the examples."""
from products import verify, check_small
from normal_forms import D, W
from pathlib import Path
import json
from math import gcd, prod, isqrt

path = Path(__file__).resolve().parent
check_small()
for cap, target in [(W*W, [D]), (7*D//3, [D, 7*D//3])]:
    found = []
    data = verify(1, 4, 1, product_cap=cap, inspect_product=found.append)
    assert sorted(found)==target
    print('cap',cap,'products',target)
for m in (D, 7*D//3):
    v=m
    sigma=1
    for p in range(3,90,2):
        term=1
        while v%p==0:
            term=term*p+1
            v//=p
        sigma*=term
    assert v==1 and sigma>4*m
    print('surplus over four times the product',sigma-4*m)
data=json.loads((path/'squares.json').read_text(encoding='utf8'))
assert int(data['N'])==2589674701912135800330270174 and len(data['squares'])==4
for j,row in enumerate(data['squares']):
    v=int(data['N'])+j
    assert int(row['n'])==v
    factors=row['factors']
    r=int(row['residual'])
    assert len(set(p for p,e in factors))==len(factors)
    assert all(p>=2 and e>=1 and all(p%k for k in range(2,isqrt(p)+1)) for p,e in factors)
    d=prod(p**e for p,e in factors)
    assert d*r==v and r>1 and gcd(r,d)==1
    lower=prod((p**(2*e+1)-1)//(p-1) for p,e in factors)*(1+r+r*r)
    assert lower>2*v*v
    print('base',v,'lower bound for surplus of square',lower-2*v*v)
