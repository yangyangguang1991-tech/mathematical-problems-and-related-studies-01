"""Direct arithmetic checks for word constants, inverse steps and tiling."""
from itertools import product
from math import prod
from collections import Counter

def check_words(L,m,R,n):
    seen=set()
    for w in product(range(L),repeat=n):
        q=sum(i!=0 for i in w)
        A=sum(L**i*m**sum(j!=0 for j in w[i+1:])*R[w[i]] for i in range(n))
        x=-A*pow(m,-q,L**n)%(L**n)
        seen.add(x)
        y=x
        for j in w:
            assert y%L==j
            y=((m if j else 1)*y+R[j])//L
        assert y*L**n==x*m**q+A
    assert len(seen)==L**n
    return len(seen)

def valuation(x,p):
    assert x!=0
    i=0
    while x%p==0:
        x//=p
        i+=1
    return i

def test_inverse(L,m,r,N):
    primes=[p for p in range(2,m+1)if m%p==0 and all(p%a for a in range(2,p))]
    C=1
    while any((L**C-1)%(4 if p==2 else p) for p in primes):
        C+=1
    M=prod(p**(valuation(r,p)+valuation(L**C-1,p)) for p in primes)
    y=r*pow(L-m,-1,M)%M+M*(abs(r)+1)
    def belongs(z):
        return ((L-m)*z-r)%M==0
    t0=1
    while L**t0<2*m+1:
        t0+=1
    h=C*m
    T=t0+h-1
    def construct(Y,B=0):
        if B>=N:
            yield "1",Y
            return
        for digit,cost in (("1",T),("0",h)):
            for code,w in construct(Y,B+cost):
                yield digit+code,w
    actual=Counter()
    starts=set()
    for code,Y in construct(y):
        k=n=q=0
        word=""
        for digit in code:
            if digit=="0":
                k+=1
                continue
            good=[t for t in range(t0,T+1) if (t-1)%C==0 and
                (L**t*Y-r)%m==0 and belongs((L**t*Y-r)//m)]
            assert len(good)==1
            t=good[0]+k*h
            z,j=divmod(L**t*Y-r,m)
            assert not j and z%L==1 and 2*Y<=z<=L**t*Y and belongs(z)
            Y=z
            n+=t
            q+=1
            k=0
            word="1"+"0"*(t-1)+word
        assert n<=N+2*T and not k and len(word)==n
        assert (Y,n) not in starts
        starts.add((Y,n))
        for letter in word:
            assert Y%L==int(letter)
            Y=(m*Y+r)//L if letter=="1" else Y//L
        assert Y==y
        actual[n,q]+=1
    print("Inverse",L,m,r,"cost threshold",N,"words",sum(actual.values()),"groups",len(actual))

def main():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled.")
    n=0
    for L,m in [(2,3),(3,2),(3,5),(4,5),(5,6),(6,5),(7,3)]:
        for shift in (0,1,-1):
            r=[0]+[(-m*j)%L+L*shift for j in range(1,L)]
            n+=check_words(L,m,r,5)
    print("Input classes",n)
    for args in [(2,3,1,80),(3,2,1,48),(5,6,4,125),(4,3,-3,39)]:
        test_inverse(*args)
    for scale in (1,3,5,15,25):
        constants=set()
        for w in product([0,2,3,5],repeat=4):
            if w.count(0)!=1:
                continue
            v=sum(scale*4**i*5**sum(x!=0 for x in w[i+1:])*t for i,t in enumerate(w))
            constants.add(v)
        diff={a-b for a in constants for b in constants}
        assert len(constants)==108 and len(diff)==1665
        assert {scale*x for x in range(-255,256)}<=diff
    print("Five scaled digit sets checked.")

if __name__=="__main__":
    main()
