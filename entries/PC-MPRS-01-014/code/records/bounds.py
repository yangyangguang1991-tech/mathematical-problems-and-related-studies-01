"""Rational checks for the analytic part of PC-MPRS-01-014, no floating-point arithmetic."""
from fractions import Fraction as F

def interval(u):
    # j=0,...,4 followed by the geometric upper bound, positive arguments.
    a=2*sum(u**(2*j+1)/(2*j+1) for j in range(5))
    return a,a+2*u**11/(11*(1-u*u))

def verify(test):
    if not test:
        raise ArithmeticError("constant check")

l2,u2=interval(F(1,3))
l54,u54=interval(F(1,9))
l85,u85=interval(F(3,13))
verify(u2<F(7,10))
verify(u2+F(1,4)+F(1,9)+F(1,3)<F(14,10))
verify(3*l2+l54>F(23,10) and 3*u2+u54<F(5,2))
verify(u85<F(4705,10000))
verify(F(5,2)+F(14,10)<4)
print("Logarithms, factorial error and prime reciprocal sum bounds verified.")
lower=1-2*(F(4705,10000)+F(4,345))
cut=F(35,1000)
verify(lower>cut)
verify(F(12562,10000)<F(8,5))
verify(800*F(11,40)-240==-20)
upper10=F(8,5)**10*F(2000,10**20)
verify(upper10<cut**10)
print("Assuming all small values are residues, S/H >",lower,">",cut)
print("Burgess comparison, (abs(S)/H)^10 <",upper10,"< (7/200)^10")
print("Contradiction for 10^300 < p <= 10^800.")
