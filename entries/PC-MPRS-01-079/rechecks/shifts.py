"""Check the complete scaling test using residual valuations and modular powers."""
from math import gcd

def digit(p,a,v,u):
    assert gcd(p,u)==1
    q=p**a
    n=(p**v)*u
    return (p**((v*n)%a)*pow(u,n,q))%q

def direct(b,n):
    z=n**n
    while z%b==0:
        z//=b
    return z%b

assert [direct(9,9),direct(9,27),direct(8,8),direct(8,32)]==[1,3,1,2]
cases=0
for p in (2,3,5,7,11):
    for a in range(1,19):
        c=a
        while c%p==0:
            c//=p
        for h in range(1,61):
            want=h%c==0 and (p**h-1)%c==0
            got=all(digit(p,a,a+v,u)==digit(p,a,a+v+h,u)
                    for v in range(6) for u in range(1,10) if u%p)
            assert got==want
            if not want:
                assert any(digit(p,a,a+v,1)!=digit(p,a,a+v+h,1) for v in (0,1))
            cases+=1
print("Scaling cases",cases)
print("Lemma 5 counterexamples",direct(9,9),direct(9,27),direct(8,8),direct(8,32))
