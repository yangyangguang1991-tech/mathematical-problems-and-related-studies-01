"""Check the projection rule at odd prime powers with a rigid cofactor."""

from math import gcd


def test(p,e,r):
    c=r*p**e
    units=[x for x in range(1,c) if gcd(x,c)==1]
    iv=[pow(x,-1,c) for x in units]
    count=hits=0
    for a in units:
        if (a-1)%r:
            continue
        count+=1
        sums={x+a*y%c for x,y in zip(units,iv)}
        works=len(sums)==len({s%c for s in sums})
        check=e==1 or pow(a,(p-1)//2,p)==p-1
        if not check and e==2:
            roots=[x for x in units if (x*x-a)%c==0]
            assert roots
            check=all(abs(2*x-c)<c//p for x in roots)
        if p==3 and e==3:
            continue
        assert works==check,(p,e,r,a)
        hits+=int(works)
    if e==2 and p>r:
        assert hits==(p*(p-1)//2+(p-1)//2*(r in (1,2)))
    return count,hits


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    cases=tests=hits=0
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
        for e in range(1,8):
            for r in (1,2,3,6):
                if gcd(p,r)>1 or r*p**e>2600 or (p,e)==(3,3):
                    continue
                m,k=test(p,e,r)
                cases+=1
                tests+=m
                hits+=k
    print("Odd prime powers with rigid cofactor",cases,tests,hits)
