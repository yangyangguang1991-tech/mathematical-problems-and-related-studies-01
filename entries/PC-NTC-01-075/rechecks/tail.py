"""Finite checks for stripped tower blocks. Run with assertions enabled."""
from math import lcm

def strip(x,b,q):
    while x%b==0:
        x//=b
    return x%q

def direct(n,h,b,k):
    e=n if h==2 else n**n
    return strip(n**e,b,b**k)

def limb(n,h,a,k):
    q=a*k
    Q=2**q
    v=(n&-n).bit_length()-1
    u=n>>v
    L=lcm(a,1 if q==1 else 2 if q==2 else 2**(q-2))
    E=(n if h==2 else n**n)%L
    return ((1<<(v*E%a))*pow(u,E,Q))%Q

tests=0
for h,cap in [(2,80),(3,6)]:
    for a in (1,2,3,4,5,6,8,16):
        for k in range(1,5):
            for n in range(1,cap+1):
                assert limb(n,h,a,k)==direct(n,h,2**a,k)
                tests+=1
print("Direct integer comparisons",tests)
assert limb(2,3,8,1)==16 and limb(4,3,8,1)==1
# At height three even inputs give 1. At height two evaluate the shifted index n+Q.
windows=0
for a in (1,2,4,8):
    for k in range(1,11//a+1):
        q=a*k
        Q=2**q
        for h in (2,3):
            def tail(n):
                if h==3 and not n%2:
                    return 1
                if h==2:
                    return limb(n+Q,h,a,k)
                return pow(n,pow(n,n,Q),Q)
            word=[tail(i) for i in range(1,Q+1)]
            first=1+max([0]+[i for i in range(1,Q+1) if word[i-1]!=limb(i,h,a,k)])
            assert first==1 if h==2 else first<=max(1,q)
            for n in range(first,first+2*Q):
                assert limb(n,h,a,k)==word[(n-1)%Q]
            if first>1:
                assert limb(first-1,h,a,k)!=limb(first-1+Q,h,a,k)
            assert (word[:Q//2]==word[Q//2:])==(Q==2)
            windows+=1
print("Two-period windows",windows)
print("Height 3, base 256, width 1, first periodic index",3)
