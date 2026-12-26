from fractions import Fraction as F

def minuslog(z):
    x = (1-z)/(1+z)
    L = 2*sum(x**(2*j+1)/(2*j+1) for j in range(13))
    return L, L+2*x**27/(27*(1-x*x))

def integrals(t):
    A = t + sum((-1)**(j-1)/(j*(1+j*t)) for j in range(1,1000))
    J = 1 - sum((-1)**(j-1)/(1+j*t)**2 for j in range(1,1000))
    return A-1/(1000*(1+1000*t)), A, J, J+1/(1+1000*t)**2

upper = F(3486,10000)
assert minuslog(F(1,2))[1]/2 < upper
for lo,hi,s in [(500,549,53),(549,570,60),(570,777,84),(777,1000,600)]:
    t = F(s,100)
    A = integrals(t)[1]
    for z in [F(lo,1000),F(hi,1000)]:
        assert z*A-t*(1-minuslog(z)[1]) < upper
z,t = F(5522,10000),F(587,1000)
a,b,c,d = integrals(t)
assert z*c>1-minuslog(z)[0]
assert z*(a-t*d)>F(3485,10000)
print("0.3485 < gamma < 0.3486")
