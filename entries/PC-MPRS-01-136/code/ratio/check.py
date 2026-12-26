"""Exact comparisons for PC-MPRS-01-136-N53. Python standard library. Run without -O."""
from fractions import Fraction as R
if not __debug__:
    raise RuntimeError("Assertions must be enabled.")

one = R(1)
A, a, third = R(1,21), R(2,7), R(1,3)
def f(x):
    return one/x - one/(1-x)
def p(s):
    return f(third-s)
def q(s):
    return f(third+s)
def w(y):
    return q(y)-p(y/2)/2
def h(y):
    return ((third+y)**-2 + (2*third-y)**-2
            + ((third-y/2)**-2 + (2*third+y/2)**-2)/4)
def hp(y):
    return (-2*(third+y)**-3 + 2*(2*third-y)**-3
            + ((third-y/2)**-3 - (2*third+y/2)**-3)/4)
def g(s):
    return p(s)-2*q(2*s)
def gp(s):
    x = third-s
    return 2/x**2 + 1/(1-x)**2 + 4/(1-2*x)**2
def l(z):
    return R(14,15)-R(16,7)*(1-z)
def J(z):
    return R(7,32)*max(0,l(z))**2
def nu(z):
    return (1+(1-z)*(3*z-1))/8

assert A == third-a and 2*A < R(1,6)
assert hp(A)<0 and h(A)>R(63,5) and h(A/2)>R(66,5)
assert w(A)>0 and R(3,4)>R(22,5)*A
assert 4/a**3 < 16/(1-2*a)**3 and gp(A)>48 and g(A)==R(14,15)
assert l(0)<0 and l(one)==g(A)
left,right = R(3,5),R(19,25)
v=min(nu(left),nu(right))
assert v == R(817,5000) and 17*v < h(A)/2
m1=w(A)/2+17*v*A-J(one)
m2=w(A)/2+17*A/8-(J(one)-J(right)+J(left))
assert m1>R(9,10000) and m2>R(2,1000)
print("PC-MPRS-01-142 prefix certificate: w(A) =",w(A),"h(A) =",h(A),"h(A/2) =",h(A/2))
print("PC-MPRS-01-142 gain margins (hit, miss):",m1,m2)
c=R(9,4)
assert R(7,6)**3<c and c<R(5,2)  # e > 1+1+1/2
b=R(7,20)
assert (3*b*(1-b)/(2*a))**3<c and (3/(8*a))**20 < c**7
d=third**2*(1-2*third)/(a**2*(1-2*a))
assert d==R(343,324) and (R(3,2)*d)**7<c**4 and (R(45,28)*d)**3<c**2
assert R(4,3)**3>c
print("PC-MPRS-01-142 variable upper endpoints and the counterexample at 1/4: passed.")
# An interval (i/d,(i+1)/d) contributes one unit of width. For k such intervals
# a sum can hit one exactly when the sum of left indices is in (d-k,d).
def grid(d):
    count=equal=0
    start=(2*d+6)//7
    def visit(i,chosen,pairs,exp_mass):
        nonlocal count,equal
        if chosen:
            count+=1
            top=chosen[-1]+1
            assert exp_mass**d <= c**top
            if exp_mass**d == c**top:
                equal+=1
                assert 2*top==d or top==d
                assert d%6==0
                assert chosen==[j for j in range(top) if (d<=3*j and 2*j<d) or 2*d<=3*j]
        for j in range(i,d):
            # k=2,3. Four terms exceed one. Repetitions are allowed.
            if d-1-j in chosen or 2*j==d-1:
                continue
            js=chosen+[j]
            ps=pairs|{j+k for k in js}
            if d-1-j in ps or d-2-j in ps:
                continue
            visit(j+1,js,ps,exp_mass*R(j+1,j))
    visit(start,[],set(),one)
    return count,equal

tests=[grid(d) for d in range(3,25)]
assert sum(v for _,v in tests)==8
print("PC-MPRS-01-142 open grid checks (d = 3..24):", sum(n for n,_ in tests), "admissible nonempty sets, 8 equalities.")
print("PC-MPRS-01-136 and PC-MPRS-01-144 are analytic. Finite checks do not replace a proof or verify priority.")