"""A covering certificate for all primes, including where integer images coalesce."""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent

@lru_cache(None)
def prime_factors(n):
    result=set()
    d=2
    while d*d<=n:
        if n%d==0:
            result.add(d)
            while n%d==0: n//=d
        d=3 if d==2 else d+2
    if n>1: result.add(n)
    return result

def exceptional(A, x, scale):
    B=set(A)-{x}
    assert B=={-u for u in B}
    assert all(scale**2 % u==0 and scale**2//u in B for u in B)
    forbidden={abs(z) for z in [x,scale,*B]}
    forbidden.update(abs(u-v) for u,v in combinations(A,2))
    for u,v in combinations_with_replacement(B,2):
        forbidden.update((abs(2*x-u-v),abs(x*x-u*v)))
    assert 0 not in forbidden
    primes=set()
    for n in forbidden: primes.update(prime_factors(n))
    return sorted(primes)

def sizes(A,p):
    V=sorted({a%p for a in A})
    if 0 in V: return []
    I=[pow(a,-1,p) for a in V]
    return [len(V),len({(x+y)%p for x,y in combinations_with_replacement(V,2)}),
            len({(x-y)%p for x in V for y in V}),
            len({x*y%p for x,y in combinations_with_replacement(V,2)}),
            len({x*i%p for x in V for i in I})]

def maximal_pool(p):
    if p==29:return [1,3,5,7,9,11,14,16,19,21,23,25,27]
    return sorted({2,p-3,p-1,*range(5,p-5,2)})

def check(record):
    A=record["integer_set"]
    k=len(A)
    x,scale=record["x"],record["scale"]
    B=set(A)-{x}
    assert len(B)==k-1 and x not in B and 0 not in A
    H={u+v for u,v in combinations_with_replacement(B,2)}
    J={u*v for u,v in combinations_with_replacement(B,2)}
    assert {x+b for b in B}<=H and {x*b for b in B}<=J
    assert 2*x not in H and x*x not in J
    bad=exceptional(A,x,scale)
    assert bad==record["exceptional_primes"]
    needed={p for p in bad if p>=23}
    needed.update(n for n in range(23,2*k+3) if prime_factors(n)=={n})
    assert needed==set(map(int,record["finite_witnesses"]))
    for p in sorted(needed):
        example=record["finite_witnesses"][str(p)]
        c=sizes(example,p)
        assert c and c[0]==min(k,(p-3)//2) and c[1]>c[2] and c[3]>c[4],(k,p,c)
    print(f"k={k}: {len(bad)} exceptional primes, largest {max(bad)}; "
          f"{len(needed)} explicit prime-field sets verified.")

if __name__=="__main__":
    reports=json.loads((HERE/"uniform.json").read_text(encoding="utf-8"))
    for record in reports:check(record)
