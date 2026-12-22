"""A finite graph extension of the conditional upper bound for c_6."""
from fractions import Fraction as Q
from math import isqrt, prod


def sieve(L):
    f=bytearray(b'\1')*(L+1)
    f[:2]=b'\0\0'
    for p in range(2,isqrt(L)+1):
        if f[p]:
            f[p*p::p]=bytes(1+(L-p*p)//p)
    return f


def graph():
    # For odd primes r,s>3 the only possible edge prime is 5 modulo 6.
    # Mark all composites of that form by a factor <= sqrt(L).
    L=10**8
    prime=sieve(200000)
    f=bytearray(b'\1')*((L+1)//6)
    for p in range(5,isqrt(L)+1):
        if not prime[p]:
            continue
        start=p*(p+(2 if p%6==5 else 4))//6
        if start<len(f):
            f[start::p]=bytes(1+(len(f)-1-start)//p)
    nodes=[p for p in range(101,100000) if prime[p] and not prime[2*p+1]]
    scale=10**15
    stars=[0]*len(nodes)
    lower=upper=edges=0
    for i,r in enumerate(nodes):
        for j in range(i+1,len(nodes)):
            s=nodes[j]
            q=2*r*s+1
            if q>L:
                break
            if q%6==5 and f[q//6]:
                edges+=1
                d=(r-1)*(s-1)
                lower+=scale//d
                upper+=(scale+d-1)//d
                stars[i]+=(scale+s-2)//(s-1)
                stars[j]+=(scale+r-2)//(r-1)
    # Union lower bound. Count pairs of disjoint edges via the full square.
    # For pairs meeting at a vertex use the conditional second moment there.
    star_sum=sum((w*w+r-2)//(r-1) for w,r in zip(stars,nodes))
    union=Q(2*scale*lower-upper*upper-star_sum,2*scale**2)
    H=[7,13,17,19,31,37,43,47,59,61,67,71,73,79,97]
    assert H==[p for p in range(5,101) if prime[p] and not prime[2*p+1]]
    clear=prod(Q(p-2,p-1) for p in H)
    # Output of conditional.py 100000000 15, rounded upward.
    previous=Q(10976456127349092114,10**20)
    bound=previous*(1-clear*union)
    print("Outside primes and edges",len(nodes),edges)
    print("Floor of union lower bound times 10^9",union*10**9//1)
    print("Ceiling of improved bound times 10^12",-((-bound*10**12)//1))
    assert (len(nodes),edges)==(8406,115677)
    assert union>Q(18374,10**6)
    assert bound<Q(108659,10**6)
    assert bound/(Q(1,4)-bound)<Q(769,1000)


if __name__=="__main__":
    graph()
