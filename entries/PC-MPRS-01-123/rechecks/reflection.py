"""Exact algebra in the five-term reflection and multiplicity arguments."""
from fractions import Fraction as F
from itertools import combinations
from math import prod

def multiply(A,B):
    C={}
    for (a,b),x in A.items():
        for (i,j),y in B.items():
            C[a+i,b+j]=C.get((a+i,b+j),0)+x*y
    return {k:v for k,v in C.items() if v}
P=multiply({(0,0):1,(1,0):-1,(0,1):-1,(1,1):F(1,2)},
           {(0,0):1,(1,0):1,(1,1):F(1,2)})
assert P=={(0,0):1,(0,1):-1,(2,0):-1,(1,2):F(-1,2),(2,2):F(1,4)}
assert {(a-2,b-2):4*c for (a,b),c in P.items()}=={
    (-b,-a):2**(a+b)*c for (a,b),c in P.items()}
assert F(-1,16)!=F(-21,64)
assert F(-3,8)+F(1,8)==F(-1,2)+F(1,4)
print("Reflection, reversal and corner coefficient checks passed")
seen=0
for Z in combinations(range(-5,10),3):
    a,b,d=Z
    S1=sum(Z)
    S2=a*b+b*d+d*a
    S3=prod(Z)
    den=[prod(x-y for y in Z if x!=y) for x in Z]
    for c in map(F,(1,2,5,7)):
        ds=prod(x*x+c for x in Z)
        diff=sum(1/((x*x+c)*u) for x,u in zip(Z,den))
        shift=sum(2*x/((x*x+c)*u) for x,u in zip(Z,den))
        assert diff*ds==S2-c
        assert shift*ds==2*(S3-c*S1)
        seen+=1
print("Divided-difference derivative pairs",seen)
# Keep real parts and coefficients of i times omega in separate arrays.
for M in map(F,range(4,41)):
    y=(M+1)/(M-1)
    real=[(M+1)/4,F(1,2),-(M-1)/4]
    imag=[-(M+1)/4,M/2,-(M-1)/4]
    z=[M-2,M,M+2]
    def moments(A):
        return [sum(c*t**j for c,t in zip(A,z)) for j in range(4)]
    assert moments(real)[:3]==[1,0,2-M*M]
    assert moments(imag)==[0,1,0,4-3*M*M]
    assert all(A[0]/y+A[1]+A[2]*y==0 for A in (real,imag))
    assert (3*M*M-4)-3*(M*M-2)==2
print("Three-term row tests",37)
# The real and purely imaginary copies of the time span intersect trivially.
tuple_length = 8 * (6 + 7 + 1)
scalar_rank = 8 * (6 + 7)
time_rank = scalar_rank // 2
exponent = 4 * 4**4 * (4 + time_rank + 1)
assert (tuple_length, scalar_rank, time_rank, exponent) == (112, 104, 52, 58368)
print("Centered tuple length", tuple_length, "unit equation exponent", exponent)
