"""Rational enclosures for the real inequalities in the five-point proof."""
from fractions import Fraction as F

def require(x,label):
    if not x:
        raise ArithmeticError(label)
def exp(t):
    if t<0:
        a,b=exp(-t)
        return 1/b,1/a
    term=s=F(1)
    for j in range(1,51):
        term*=t/j
        s+=term
    assert t<52
    return s,s+term*t/51/(1-t/52)
def ch(t):
    a,b=exp(t)
    return (a+1/b)/2,(b+1/a)/2
def th(t):
    a,b=exp(2*t)
    return (a-1)/(a+1),(b-1)/(b+1)

rows=[(57,57,228,261,253),(35,175,175,2245,1237),(60,180,180,2835,822)]
for row in rows:
    a,b,g,L,R=[F(z,100) for z in row]
    left=ch(a+b)[0]*exp(b)[0]/ch(a)[1]
    right=(1+b/a)*(1+b/g)*(1+exp(-2*g)[1])
    require(left>L>R>right,('gap table',row,float(left),float(right)))
    assert 1+th(a+b)[0]-1/(a+b)-1/(g+b)>0
    print("Gap range",str(a),str(b),str(g),"verified")
assert th(F(6,5))[0]**2>F(2,3)
assert 32*F(5,2)**5<22*exp(F(5))[0]
assert 1-th(F(1))[0]<1/th(F(1))[1]-1
assert F(6,5)*th(F(6,5))[0]>1
assert F(23,20)*(1+F(2,3)/F(316,100))**3<F(9,4)
assert F(316,100)**2<10
for num,J,t,lower,base in ((4,2,114,704,220),(4,4,228,2562,220),
                           (3,2,70,508,181),(3,3,120,773,181)):
    x=F(base,100)+(F(1,1000) if base==220 else 0)
    assert x**7<2**(2*num)
    assert x**J+x>F(lower,100)>4*ch(F(t,100))[1]
assert 4*ch(F(2))[1]<20 and 4*ch(F(4,5))[1]<6
assert exp(F(315,100))[0]>20 and exp(F(36,10))[0]>14
assert exp(F(2))[0]>4
print("Norm inequalities and endpoint tests verified")
# The numerator of the quadratic interpolation condition at nodes
# 0,p,q,r has the parity signs used in Section 1 of the companion proof.
def cross(n,x):
    p,q,r=n
    A=(r-q)*(q-p)*(r-p)
    B=q*r*(r-q)
    C=p*r*(r-p)
    D=p*q*(q-p)
    return -A+B*(-x)**p-C*(-x)**q+D*(-x)**r
assert cross((1,2,4),3)==0
assert [n for n in range(50) if 1-12*n+8*n*n==(-3)**n]==[0,1,2,4]
for a in range(8,300):
    assert 3*2**(a+1)>=(2*a+3)*a*a
for a in range(1,300):
    assert 2**(a+1)>=a*a
print("Quadratic witness verified")
# Count exact four- and five-point sets using midpoint completions.
from itertools import combinations
def complete(V):
    V=set(V)
    for p,q in combinations(sorted(V),2):
        if (p+q)%2:
            continue
        c=(p+q)//2
        U=sorted(V|{c}|{2*c-i for i in V})
        if len(U)==5 and (c-U[0])%2==1 and (c-U[1])%2==0:
            return True
    return False
def counts(X):
    good=extra=0
    for r,s,t,u in combinations(range(X),4):
        if (t-s)%2==0 and ((s-r)%2 or (u-t)%2):
            good+=1
            extra+=complete([r,s,t,u])
    S=D=0
    for b in range(3,X+1,2):
        for a in range(2,b,2):
            S+=max(0,X-2*b)
            D+=max(0,X-a-b)
    assert extra==3*S+2*D
    return good-extra,S
for X in range(1,33):
    a,b=counts(X)
print("Exact sets in a window of 32, four points",a,"five points",b)
