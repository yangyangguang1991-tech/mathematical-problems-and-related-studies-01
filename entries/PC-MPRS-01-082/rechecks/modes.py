"""Truncated denominator law and direct checks for fixed prime cutoffs."""
from collections import Counter
from math import gcd,isqrt,lcm,prod
from fractions import Fraction as Q

def sieve(limit):
    s=bytearray(b'\1')*(limit+1)
    s[:2]=b'\0\0'
    for p in range(2,isqrt(limit)+1):
        if s[p]:
            s[p*p::p]=bytes(1+(limit-p*p)//p)
    return s

def val(x,r):
    result=0
    while x%r==0:
        result+=1
        x//=r
    return result

def test():
    primes=[2,3,5,7,11,13,17,19]
    L=lcm(*(p-1 for p in primes))
    V=Counter(gcd(k-1,L) for k in range(1,L+1) if gcd(k,L)==1)
    def D(t):
        return prod(p for p in primes if t%(p-1)==0)
    def idx(d):
        return lcm(*(p-1 for p in primes if d%p==0))
    C=Counter()
    for t,num in V.items():
        C[D(t)]+=num
    print("Truncated modulus, units, atoms",L,sum(C.values()),len(C))
    assert all(gcd(t,idx(D(t)))==idx(D(t)) for t in V)
    pairs=0
    for A in C:
        for B in C:
            if B==A or B%A:
                continue
            pairs+=1
            a,b=idx(A),idx(B)
            R=Q(1)
            for r in (2,3,5):
                i,j=val(a,r),val(b,r)
                if i<j:
                    R*=Q(1,r**(j-i-1)*(r-1 if i else r-2))
            # Finite truncation can have equality. Check the entire
            # family of extensions with the extra predecessors divisible by b.
            S=[r for r in (2,3,5) if val(a,r)<val(b,r)]
            upper=sum(num for t,num in V.items() if D(t)==A and
                      all(val(t,r)==val(a,r) for r in S))
            lower=sum(C[d] for d in C if d%B==0 and
                      all((q-1)%b==0 for q in primes if d%q==0 and B%q))
            assert lower<=upper*R<=C[A]
    print("Comparable pairs",pairs)
    assert 4*C[30]<=3*C[6] and 3*C[42]<=2*C[6] and 2*C[2730]<=C[6]

def counts(limit):
    f=sieve(limit)
    D=[1]*((limit+1)//2)
    for d in range(1,len(D)//2+1):
        if f[2*d+1]:
            for m in range(2*d,len(D),d):
                D[m]*=2*d+1
    nonsafe=[2*m+1 for m in range(2,len(D)) if f[2*m+1] and D[m]==3 and not f[m]]
    assert nonsafe[0]==239
    for x,row in [(10**5,[1135,600,480,275]),(10**6,[8772,4312,3543,1933])]:
        c=Counter(2*D[m] for m in range(2,x//2) if f[2*m+1])
        assert row==[c[i] for i in (6,30,42,66)]
        print(x,*row)
    assert 19865*50847534<1010251*10**6<19875*50847534
    print("Last Table 6 ratio to five places",format(1010251/50847534,'.5f'))

if __name__=="__main__":
    test()
    counts(10**6)
