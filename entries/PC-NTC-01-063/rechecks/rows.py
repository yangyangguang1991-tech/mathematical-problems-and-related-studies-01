"""Check cancellation for the three-digit critical constant by residue classes.
The prefix aggregate uses a fixed-residue binomial expansion, followed by row sums.
No CRT, giant power series truncation or precomputed digit file is used.
"""
from math import gcd,isqrt
from fractions import Fraction
p=9091; M=p*p; Q=1000; P=Q*Q
assert all(p%i for i in range(2,isqrt(p)+1))
assert [pow(10,n,p) for n in (1,2,5,10)]==[10,100,p-1,1]
assert (10**10-1)%(p*p)!=0
assert pow(10,15000,3)==pow(10,15000,101)==1

def trim(x):
    assert x
    while x%10==0: x//=10
    return x%Q

# On 1<=a<=1000,0<=j<1000 evaluate the stable cycle at n=P+a+1000j.
# For u=a+i, mod P: (u+1000j)^n=u^(P+a-1)(u^1000)^j (u+1000ja).
def checksum():
    U=0; pre=[]
    for a in range(1,Q+1):
        base=list(range(a,a+3))
        last=[pow(u,P+a-1,P) for u in base]
        ratio=[pow(u,Q,P) for u in base]
        row=0
        for j in range(Q):
            n=a+Q*j
            if (n+1)%(5*Q)==0: digit=Q
            else:
                v=sum(c*(u+Q*j*a) for u,c in zip(base,last))%P
                digit=trim(v)
            row+=digit
            if j==0 and a<=5: pre.append(digit)
            last=[c*z%P for c,z in zip(last,ratio)]
        U=(U+row*pow(Q,-a,p))%p
    return U,pre

U,st=checksum()
early=[trim(sum((n+i)**n for i in range(3))) for n in range(1,6)]
h=sum((Fraction(early[n-1]-st[n-1],Q**n) for n in range(1,6)),Fraction())
assert U==8097 and h==Fraction(-1501,2000)
assert pow(Q,P,p)==pow(Q,Q,p)==1

def geom(y,len_,mod):
    v=0
    for _ in range(len_): v=(v*y+1)%mod
    return v
def N(y):
    return (y*geom(y,100,M)**2-9*pow(y,10,M)*geom(pow(y,10,M),10,M)**2-9*pow(y,100,M))%M

def reciprocal_Pstar(y):
    z=0
    for i in range(Q):
        z=((z+(i if i%10 else 0))*y)%M
    return z
# Track the exact scaled prefix mod p^2, not its closed congruence.
y=pow(10,15000,M);A=0; phases=[]
for m in range(11):
    V=(pow(y,100,M)-1)%M
    assert V%p==0 and V!=0 and N(y)==p
    if m:
        ratio=10**m//2 # V/L mod p, as L=0 mod p
        num=(2000*U*ratio*V-1501*V*V-2000*Q*(A*V+N(y)))%M
        assert gcd(num,M)==p
        phases.append((num//p)*pow(2000,-1,p)%p)
    A=(A*geom(pow(y,100,M),10,M)+reciprocal_Pstar(y))%M
    y=pow(y,10,M)
assert phases==[7538,2643,7266,1651,6508,1171,2610,6936,7442,781]
answer=9000*Fraction(2000,p)**5
print('period sum, early blocks, stable blocks, correction',U,early,st,h)
print('numerator divided by p and scaled modulo p',phases)
print('critical liminf',answer)
