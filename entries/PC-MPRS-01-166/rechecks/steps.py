"""Check the filtration of progression labels for prime and composite moduli."""
import math
from itertools import product

def test():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    cases=prefixes=0
    for L,m in [(3,2),(4,3),(6,5),(8,3),(9,4),(10,7),(12,5)]:
        for w,r in product([1,2,3,4,5,6,8,9,10,12,15,18,-2,-5],(1,2,3)):
            if w%L==0 or L**r>350:
                continue
            g=[L**j//math.gcd(L**j,w) for j in range(r+1)]
            assert all(t%s==0 and 2<=t//s<=L for s,t in zip(g,g[1:]))
            total=large=0
            for x in range(L**r):
                words={}
                for i in range(g[-1]):
                    y=x+i*w
                    row=[]
                    for _ in range(r):
                        j=y%L
                        row.append(j)
                        y=((m*y+(-m*y)%L) if j else y)//L
                    for h in range(r+1):
                        key=(h,i%g[h])
                        assert words.setdefault(key,row[:h])==row[:h]
                assert len({tuple(words[r,i])for i in range(g[r])})==g[r]
                i=0
                gap=0
                for h in range(r):
                    a,b=i,i+g[h]
                    v,z=words[h+1,a][-1],words[h+1,b][-1]
                    assert v!=z
                    if z==0:
                        i=b
                    gap+=(v==0 or z==0)
                total+=gap
                large+=gap*L>=r
                prefixes+=1
            assert L*total==2*r*L**r and (L-1)*large>=L**r
            cases+=1
    print("Steps and depths, prefixes",cases,prefixes)

if __name__=="__main__":
    test()
