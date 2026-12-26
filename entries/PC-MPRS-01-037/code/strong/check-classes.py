"""Finite arithmetic for PC-MPRS-01-020 to PC-MPRS-01-048. All operations are exact. No input data."""
from math import prod, gcd, lcm, isqrt

def factors(n):
    assert n >= 1
    d, result = 2, []
    while d*d <= n:
        while n % d == 0:
            result.append(d)
            n //= d
        d += 1
    if n > 1:
        result.append(n)
    return result

def phi(n):
    for p in set(factors(n)):
        n = n//p*(p-1)
    return n

def odd_order(m, d):
    if gcd(m,d) != 1:
        return False
    e = phi(d)
    while e % 2 == 0:
        e //= 2
    return pow(m,e,d) == 1 % d

def seed_test():
    for m, D, a, length, h, rem in [(3,1,3,2,1,3),(886281,6625,3739,650,325,33)]:
        fs = factors(m)
        assert len(fs) == len(set(fs)) and all(p%8==3 for p in fs)
        assert D == lcm(*[(p-1)//2 for p in fs])
        assert odd_order(m,D) and pow(m,h,D)==1%D
        assert all(pow(m,h//p,D)!=1%D for p in factors(h))
        assert gcd(a,8*D)==1 and gcd(a-1,8*D)==2
        assert a%8==3 and length%4==2 and pow(a,length,8*D)==1
        assert m*pow(a,2,D)%D==1%D
        assert rem%8==m%8 and rem%9==(3 if m%8==3 else 6)
        print("seed",m,"factorization",fs,"D",D,"order",h,"a",a,"length",length,"N mod 72",rem)
    bound = 886281
    assert prod([3,11,59,83,107]) > bound and 3*59*83*107 > bound
    pool = [p for p in range(35,bound//(33*59)+1,24) if factors(p)==[p]]
    assert pool[:3]==[59,83,107]
    pairs = [(u,v) for u in pool for v in pool if u<v and 33*u*v<=bound]
    hits = [(u,v,33*u*v) for u,v in pairs if odd_order(33*u*v,lcm(5,(u-1)//2,(v-1)//2))]
    assert len(pairs)==19 and hits==[(107,251,886281)]
    print("pairs",len(pairs),"passing",hits)

def classes_test():
    # The unit CRT and the mod 3 mismatch are checked over a finite grid.
    from itertools import product
    count = [0,0,0]
    for M in range(1,160,2):
        for r,tau in product(range(M),(1,3)):
            g = gcd(r,M)
            fs = factors(g)
            L = lcm(*(p-1 for p in fs))
            if len(set(fs))!=len(fs) or any(p%8!=3 for p in fs):
                continue
            if gcd(g,L)!=1 or (r-1)%gcd(M,L):
                continue
            if M%3==0 and r%3==2 and tau==1:
                continue
            if M%9==0 and g%3==0 and r%9!=(3 if tau==3 else 6):
                continue
            q = lcm(8,M//g,L)
            sol = [b for b in range(r//g,q,M//g) if (g*b-tau)%8==0 and (g*b-1)%L==0]
            assert len(sol)==1
            b = sol[0]
            assert gcd(q,b)==1 and b%8 in (1,3) and q%16==8
            if q%3:
                count[0]+=1
            elif b%3==(1 if b%8==1 else 2):
                count[1]+=1
            else:
                assert g%3!=0 and g*b%3==1
                count[2]+=1
    print("admissible triples M <= 159 by free, matched, adjusted",*count)
    assert all(count)

if __name__=="__main__":
    seed_test()
    classes_test()
