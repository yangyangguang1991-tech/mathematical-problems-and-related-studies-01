"""Exact counts for the two classes, the short sieve, and a composite solution."""
from math import isqrt, lcm, prod
from edges import sieve

L=10**7
f=sieve(L)
eligible=f[:]
for q in range(5,1+(L+1)//2,2):
    if f[q]:
        start=2*q-1
        eligible[start::q-1]=bytes(1+(L-start)//(q-1))
print("x S C")
for j,(a,b) in enumerate([(5,1),(28,14),(159,148),(1133,1264),
                          (8770,10884),(71419,94795)],2):
    x=10**j
    S=sum(eligible[11:x+1:12])
    C=sum(f[11:x+1:12])-S
    assert (S,C)==(a,b)
    print(x,S,C)
w=10**20//4
sg=[p for p in range(5,58602) if f[p] and f[2*p+1]]
for p in sg:
    w-=w//(p-1)
assert len(sg)==761 and w<124999*10**14
print("Single exclusions and upper numerator at scale 10^20",len(sg),w)

n=310049210890163447
primes=[82163,1068107,3532967]
fac=[2,13,43,41081,6750684637]
def prime(z):
    if z<=L:
        return bool(f[z])
    for p in range(2,min(200000,isqrt(z))+1):
        if z%p==0:
            return False
    assert isqrt(z)<=200000
    return True

assert n%12==11 and prod(primes)==n and prod(fac)==n-1
assert all(prime(p) for p in primes+fac)
div=[1]
for p in fac:
    div+=[d*p for d in div]
assert len(set(div))==32
den=sorted(d+1 for d in div if prime(d+1))
assert den==[2,3]+primes
print("Prime divisors of D(n-1)",*den)

# Independent propagation to strict multiples, through 10^6.
mmax=(10**6-1)//2
common=[1]*(mmax+1)
for d in range(1,1+mmax//2):
    if f[2*d+1]:
        for m in range(2*d,mmax+1,d):
            common[m]=lcm(common[m],d)
terms=[2*m+1 for m in range(2,mmax+1) if f[2*m+1] and common[m]==m]
assert len(terms)==34647 and terms[9999]==257611
for bound,count in [(31,2),(547,31),(7927,419),(104743,4370),(100000,4183)]:
    assert sum(t<=bound for t in terms)==count
print("A397607 at ranks 1 and 10000 and count up to 10^6",terms[0],terms[9999],len(terms))
