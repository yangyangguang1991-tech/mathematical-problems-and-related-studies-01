"""Independent Fraction-based audit of the proposed even-power denominator."""
from fractions import Fraction
from math import comb, gcd
import hashlib, json, random

count = 0
failures = []
stream = hashlib.sha256()
moments = {}

def moment(m,n):
    key=(m,n)
    if key not in moments:
        moments[key]=Fraction(sum((2*j-n+1)**m for j in range(n)),n)
    return moments[key]

def test(m,n,u,h):
    global count
    C=2*u+(n-1)*h
    if C == 0:
        return
    P=sum((u+j*h)**m for j in range(n))
    S=sum(u+j*h for j in range(n))
    actual=Fraction(P,S).denominator
    U=moment(m,n)
    A,B=U.numerator,U.denominator
    L=abs(C)*(2**(m-1) if C%2==0 else 1)
    expected=L*B//gcd(L*B,abs(h)**m*A)
    W = (2*h**m*sum(j**m for j in range(1,(n+1)//2)) if n%2 else
         gcd(h,2)*(h//gcd(h,2))**m*sum((2*j-1)**m for j in range(1,n//2+1)))
    assert abs(S)//gcd(S,W)==actual
    count+=1
    row=[m,n,u,h,actual,expected,B%2]
    stream.update((json.dumps(row,separators=(",",":"))+"\n").encode())
    if actual != expected or B%2 != 1:
        failures.append(row)

for m in range(2,26,2):
    for n in range(1,81):
        for u in range(-12,13):
            for h in range(-7,8):
                test(m,n,u,h)
rng=random.Random(20261211)
for _ in range(4000):
    test(2*rng.randint(1,64),rng.randint(1,300),rng.randint(-1000,1000),rng.randint(-100,100))

recurrence_failures=[]
for n in range(1,101):
    for m in range(2,66,2):
        rhs=n**m-sum(comb(m+1,j)*moment(j,n) for j in range(0,m,2))
        if (m+1)*moment(m,n) != rhs:
            recurrence_failures.append([m,n])

assert not failures and not recurrence_failures
print("Direct quotient tests",count)
print("Central moment tests",3200)
print("Case digest",stream.hexdigest())
# Test the general rule on signed weights and powers of the sum.
trials=0
for n in range(1,10):
    for h in range(-3,4):
        z=[j*h for j in range(n)]
        b=sum(z)
        for k in range(1,8):
            for w in ([1]*n,[(-1)**j for j in range(n)],[j-1 for j in range(n)]):
                C=[comb(k,i)*sum(a*(n*x-b)**(k-i) for a,x in zip(w,z)) for i in range(k+1)]
                for r in range(1,5):
                    for u in range(-12,13):
                        S=n*u+b
                        if not S:
                            continue
                        P=sum(a*(u+x)**k for a,x in zip(w,z))
                        R=sum(c*S**i for i,c in enumerate(C))
                        assert R==n**k*P
                        e=next((i for i,c in enumerate(C) if c),k+1)
                        if all(c==0 for c in C):
                            decision=True
                        elif e<r:
                            decision=C[e]%S==0 and R%(S**r*n**k)==0
                        else:
                            decision=sum(C[i]*S**(i-r) for i in range(r,k+1))%(n**k)==0
                        assert decision==(P%S**r==0)
                        trials+=1
print("Weighted divisibility tests",trials)
