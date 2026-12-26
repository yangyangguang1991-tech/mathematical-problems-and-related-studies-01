"""Finish the eight remaining prime-support tests at 10^25 with exact certificates."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd,isqrt,prod
from pathlib import Path
import json
import sys


def perhaps_prime(n):
    """A quick classification for finding factors. Every prime is proved separately below."""
    if n<2:return False
    d=n-1
    s=0
    while d%2==0:
        d//=2
        s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n==a:return True
        if n%a==0:return False
        b=pow(a,d,n)
        if b==1 or b==n-1:continue
        for _ in range(s-1):
            b=b*b%n
            if b==n-1:break
        else:return False
    return True


def divisor(n):
    c=0
    while True:
        c+=1
        x=y=2
        g=1
        while g==1:
            x=(x*x+c)%n
            y=(y*y+c)%n
            y=(y*y+c)%n
            g=gcd(abs(x-y),n)
        if g<n:return g


@lru_cache(maxsize=None)
def factors(n):
    if n==1:return ()
    for d in range(2,1001):
        if n%d==0:return tuple(sorted((d,)+factors(n//d)))
    if perhaps_prime(n):return (n,)
    d=divisor(n)
    return tuple(sorted(factors(d)+factors(n//d)))


@lru_cache(maxsize=None)
def prove_prime(p):
    if p<1000000:
        assert p>=2 and all(p%d for d in range(2,isqrt(p)+1))
        return
    fs=factors(p-1)
    assert prod(fs)==p-1
    for q in set(fs):prove_prime(q)
    # Lucas: these tests give an element of order p-1 modulo p.
    for a in range(2,500):
        if pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1 for q in set(fs)):
            return
    raise AssertionError(f"missing Lucas certificate for {p}")


def least_exponent(n):
    fs=Counter(factors(n))
    assert prod(p**e for p,e in fs.items())==n
    for p in fs:prove_prime(p)
    limit=Fraction(prod(fs),prod(p-1 for p in fs))
    first=None
    if limit>2:
        e=1
        while True:
            sigma=prod((p**(e*k+1)-1)//(p-1) for p,k in fs.items())
            if sigma>2*n**e:
                first=e
                break
            e+=1
    return dict(factors=[[p,k] for p,k in sorted(fs.items())],
                limit=str(limit),least_abundant_power=first)


def main():
    root=Path(__file__).resolve().parent
    path=root/"candidates-input.json"
    raw=json.loads(path.read_bytes()) if path.is_file() else json.loads(Path(sys.argv[1]).read_bytes())
    assert raw["X"]==10**25 and raw["nodes"]==4340466 and raw["CRT"]==3630686 and raw["tested"]==6571904
    pairs=[dict(a=a,left=least_exponent(a),right=least_exponent(a+2)) for a in raw["unresolved"]]
    assert len(pairs)==8 and [v["a"] for v in pairs]==sorted(set(v["a"] for v in pairs))
    for row in pairs:
        if row["left"]["least_abundant_power"] and row["right"]["least_abundant_power"]:
            row["even_neighbors"]={str(j):least_exponent(row["a"]+j) for j in (-1,1,3)}
    witness_rows=[v for v in pairs if "even_neighbors" in v]
    boundary=least_exponent(10**25+1)
    assert boundary["limit"]=="10000000000000000000000001/9051901867799012250000000"
    assert boundary["least_abundant_power"] is None
    assert [[v["even_neighbors"]["-1"]["least_abundant_power"],v["left"]["least_abundant_power"],
             v["even_neighbors"]["1"]["least_abundant_power"],v["right"]["least_abundant_power"],
             v["even_neighbors"]["3"]["least_abundant_power"]] for v in witness_rows] == [
                 [1,5,7,8,3], [3,7,20,2,1], [1,3,4,4,80], [1,3,6,3,18]]
    saved=root/"power_candidates.json"
    if "--write" in sys.argv:saved.write_text(json.dumps(pairs,indent=2)+"\n",encoding="utf8")
    else:assert pairs==json.loads(saved.read_bytes())
    for row in pairs:
        print(row["a"],row["left"]["least_abundant_power"],row["right"]["least_abundant_power"])

if __name__=="__main__":main()
