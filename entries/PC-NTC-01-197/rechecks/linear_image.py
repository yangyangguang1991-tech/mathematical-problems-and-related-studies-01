"""All linear coefficients and all product residues, including zero."""

from itertools import combinations_with_replacement
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"support"/"set-01"))
from verify_local import local_count


def image_size(p,e,a,coefficients):
    """Count the distinct values of the form modulo p**e. Assume p prime."""
    assert len(coefficients)>=3 and e>0
    a%=p**e
    r=e
    b=list(coefficients)
    while r and all(x%p==0 for x in b):
        b=[x//p for x in b]
        r-=1
    if not r or not a:
        return p**r
    ans=0
    while r:
        units=[i for i,x in enumerate(b) if x%p]
        k=len(units)
        assert k
        q=p**r
        if a%p:
            if k==len(b):
                return ans+local_count(p,r,k,(a*prod(b))%q)
            if p==2:
                return ans+q//2
            return ans+(q-q//p if k==1 else q)
        if k>=2:
            if p==2 and k==len(b) and a%4==2:
                return ans+q//2
            return ans+q
        ans+=q-q//p
        i=units[0]
        b=[v if j==i else v//p for j,v in enumerate(b)]
        a//=p
        r-=1
    return ans+1


def all_products(q,b):
    mask=(1<<q)-1
    terms={1:1}
    for coeff in b:
        next_terms={}
        shifts=[(x,x*coeff%q) for x in range(q)]
        for a,word in terms.items():
            for x,s in shifts:
                z=x*a%q
                next_terms[z]=next_terms.get(z,0)|((word<<s)&mask)|(word>>(q-s))
        terms=next_terms
    return {a:word.bit_count() for a,word in terms.items()}


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    total=0
    for p,e in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(5,1),(7,1),(11,1)]:
        q=p**e
        before=total
        for d in range(3, 6 if q<=9 else 5):
            for b in combinations_with_replacement(range(q),d):
                for a,count in all_products(q,b).items():
                    found=image_size(p,e,a,b)
                    assert count==found,(q,a,b,count,found)
                    total+=1
        print(q,total-before)
    print("All coefficient multisets and products",total)
    special=0
    for p,e in [(2,7),(3,4),(5,3),(7,2)]:
        q=p**e
        for b in [(1,p,p**2),(p,p*p,0),(1,p**3,p**4,p**4),(1,1,1),(p**2,0,0),(1,1,p),(1,1,p,p),(p,p,p),(1,-1,1,1),(1,0,0)]:
            for a,count in all_products(q,b).items():
                assert count==image_size(p,e,a,b),(q,a,b,count)
                special+=1
    print("Additional cases",special)
